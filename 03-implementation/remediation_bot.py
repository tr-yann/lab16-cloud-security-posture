"""Guardrail remediation for public S3 bucket findings from Security Hub.

The handler deliberately fails closed: malformed events and AWS API failures
raise exceptions so the Lambda invocation can be retried and alarmed.
"""
from __future__ import annotations

import re
from typing import Any

_BUCKET_NAME = re.compile(r"^[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]$")


def extract_bucket_names(event: dict[str, Any]) -> list[str]:
    """Extract and validate S3 bucket names from Security Hub resources."""
    try:
        findings = event["detail"]["findings"]
    except (KeyError, TypeError) as exc:
        raise ValueError("Event must contain detail.findings.") from exc
    if not isinstance(findings, list):
        raise ValueError("detail.findings must be a list.")

    names: set[str] = set()
    for finding in findings:
        if not isinstance(finding, dict):
            continue
        resources = finding.get("Resources", [])
        if not isinstance(resources, list):
            continue
        for resource in resources:
            if not isinstance(resource, dict) or resource.get("Type") != "AwsS3Bucket":
                continue
            resource_id = resource.get("Id", "")
            match = re.fullmatch(r"arn:[a-z0-9-]+:s3:::(.+)", resource_id) if isinstance(resource_id, str) else None
            bucket_name = match.group(1) if match else ""
            if _BUCKET_NAME.fullmatch(bucket_name):
                names.add(bucket_name)
    return sorted(names)


def lambda_handler(
    event: dict[str, Any],
    context: Any,
    s3_client: Any | None = None,
) -> dict[str, Any]:
    """Enable all four S3 Block Public Access controls for each finding."""
    bucket_names = extract_bucket_names(event)
    if not bucket_names:
        return {"status": "no_action", "remediated_buckets": []}

    if s3_client is None:
        import boto3

        s3_client = boto3.client("s3")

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
