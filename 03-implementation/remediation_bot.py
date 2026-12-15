"""Guardrail remediation for public S3 bucket findings from Security Hub.

The handler deliberately fails closed: malformed events and AWS API failures
raise exceptions so the Lambda invocation can be retried and alarmed.
"""
from __future__ import annotations

import ipaddress
import os
import re
from typing import Any

_BUCKET_NAME = re.compile(r"^[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]$")
_BUCKET_RESERVED_SUFFIXES = ("-s3alias", "--ol-s3", ".mrap", "--x-s3", "--table-s3")


def _valid_bucket_name(name: str) -> bool:
    if not _BUCKET_NAME.fullmatch(name):
        return False
    if ".." in name or ".-" in name or "-." in name:
        return False
    if name.startswith(("xn--", "sthree-")) or name.endswith(_BUCKET_RESERVED_SUFFIXES):
        return False
    try:
        ipaddress.ip_address(name)
    except ValueError:
        return True
    return False


def extract_bucket_names(event: dict[str, Any]) -> list[str]:
    """Extract validated S3 bucket names; reject malformed Security Hub shapes."""
    try:
        findings = event["detail"]["findings"]
    except (KeyError, TypeError) as exc:
        raise ValueError("Event must contain detail.findings.") from exc
    if not isinstance(findings, list):
        raise ValueError("detail.findings must be a list.")

    names: set[str] = set()
    for finding_index, finding in enumerate(findings):
        if not isinstance(finding, dict):
            raise ValueError(f"Finding at index {finding_index} must be an object.")
        resources = finding.get("Resources")
        if not isinstance(resources, list):
            raise ValueError(f"Resources for finding {finding_index} must be a list.")
        for resource_index, resource in enumerate(resources):
            if not isinstance(resource, dict):
                raise ValueError(
                    f"Resource {resource_index} in finding {finding_index} must be an object."
                )
            if resource.get("Type") != "AwsS3Bucket":
                continue
            resource_id = resource.get("Id")
            match = re.fullmatch(r"arn:[a-z0-9-]+:s3:::(.+)", resource_id) if isinstance(resource_id, str) else None
            if not match:
                raise ValueError(f"Malformed S3 bucket ARN in finding {finding_index}.")
            bucket_name = match.group(1)
            if not _valid_bucket_name(bucket_name):
                raise ValueError(f"Invalid S3 bucket name in finding {finding_index}.")
            names.add(bucket_name)
    return sorted(names)

def lambda_handler(
    event: dict[str, Any],
    context: Any,
    s3_client: Any | None = None,
    expected_account_id: str | None = None,
) -> dict[str, Any]:
    """Enable S3 Block Public Access only for findings in the execution account."""
    bucket_names = extract_bucket_names(event)
    if not bucket_names:
        return {"status": "no_action", "remediated_buckets": []}

    if expected_account_id is None:
        expected_account_id = os.getenv("EXPECTED_AWS_ACCOUNT_ID")
    if s3_client is None:
        import boto3

        if expected_account_id is None:
            expected_account_id = boto3.client("sts").get_caller_identity()["Account"]
        s3_client = boto3.client("s3")

    if not isinstance(expected_account_id, str) or not re.fullmatch(r"\\d{12}", expected_account_id):
        raise ValueError("EXPECTED_AWS_ACCOUNT_ID or an explicit expected_account_id is required.")

    findings = event["detail"]["findings"]
    target_accounts = {
        finding.get("AwsAccountId")
        for finding in findings
        if any(resource.get("Type") == "AwsS3Bucket" for resource in finding["Resources"])
    }
    if target_accounts != {expected_account_id}:
        raise ValueError(
            f"Refusing cross-account remediation: finding accounts {sorted(map(str, target_accounts))} "
            f"do not match execution account {expected_account_id}."
        )

    remediated = []
    for bucket_name in bucket_names:
        s3_client.put_public_access_block(
            Bucket=bucket_name,
            PublicAccessBlockConfiguration={
                "BlockPublicAcls": True,
                "IgnorePublicAcls": True,
                "BlockPublicPolicy": True,
                "RestrictPublicBuckets": True,
            },
        )
        remediated.append(bucket_name)

    return {"status": "remediated", "remediated_buckets": remediated}
