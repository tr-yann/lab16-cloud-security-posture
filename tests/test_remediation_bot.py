import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "03-implementation"))

from remediation_bot import extract_bucket_names, lambda_handler


def test_extracts_unique_s3_bucket_names():
    event = {"detail": {"findings": [
        {"Resources": [
            {"Type": "AwsS3Bucket", "Id": "arn:aws:s3:::example-bucket"},
            {"Type": "AwsS3Bucket", "Id": "arn:aws:s3:::example-bucket"},
        ]}
    ]}}
    assert extract_bucket_names(event) == ["example-bucket"]


def test_rejects_malformed_s3_bucket_arn():
    event = {"detail": {"findings": [
        {"Resources": [{"Type": "AwsS3Bucket", "Id": "not-an-arn"}]}
    ]}}
    with pytest.raises(ValueError, match="Malformed S3 bucket ARN"):
        extract_bucket_names(event)


def test_enables_all_block_public_access_controls():
    class FakeS3:
        def __init__(self):
            self.calls = []

        def put_public_access_block(self, **kwargs):
            self.calls.append(kwargs)

    client = FakeS3()
    event = {"detail": {"findings": [
        {"AwsAccountId": "123456789012", "Resources": [{"Type": "AwsS3Bucket", "Id": "arn:aws:s3:::example-bucket"}]}
    ]}}
    result = lambda_handler(event, None, client, expected_account_id="123456789012")
    assert result == {"status": "remediated", "remediated_buckets": ["example-bucket"]}
    config = client.calls[0]["PublicAccessBlockConfiguration"]
    assert all(config.values())


def test_rejects_malformed_security_hub_event():
    with pytest.raises(ValueError):
        extract_bucket_names({})


@pytest.mark.parametrize("bucket", ["bad..bucket", "192.0.2.1", "xn--invalid", "bucket--x-s3"])
def test_rejects_invalid_or_reserved_bucket_names(bucket):
    event = {"detail": {"findings": [
        {"Resources": [{"Type": "AwsS3Bucket", "Id": f"arn:aws:s3:::{bucket}"}]}
    ]}}
    with pytest.raises(ValueError, match="Invalid S3 bucket name"):
        extract_bucket_names(event)


def test_rejects_malformed_finding_resources():
    with pytest.raises(ValueError, match="Resources"):
        extract_bucket_names({"detail": {"findings": [{"Resources": None}]}})


def test_refuses_cross_account_remediation():
    class FakeS3:
        def put_public_access_block(self, **kwargs):
            raise AssertionError("S3 must not be called for a different account")

    event = {"detail": {"findings": [{
        "AwsAccountId": "999999999999",
        "Resources": [{"Type": "AwsS3Bucket", "Id": "arn:aws:s3:::example-bucket"}],
    }]}}
    with pytest.raises(ValueError, match="cross-account"):
        lambda_handler(event, None, FakeS3(), expected_account_id="123456789012")


def test_requires_expected_account_when_using_injected_client(monkeypatch):
    class FakeS3:
        def put_public_access_block(self, **kwargs):
            raise AssertionError("S3 must not be called without an account guard")

    monkeypatch.delenv("EXPECTED_AWS_ACCOUNT_ID", raising=False)
    event = {"detail": {"findings": [{
        "AwsAccountId": "123456789012",
        "Resources": [{"Type": "AwsS3Bucket", "Id": "arn:aws:s3:::example-bucket"}],
    }]}}
    with pytest.raises(ValueError, match="expected_account_id"):
        lambda_handler(event, None, FakeS3())


from moto import mock_aws


@mock_aws
def test_remediation_uses_boto3_against_mocked_s3_service():
    import boto3

    client = boto3.client("s3", region_name="eu-west-3")
    client.create_bucket(
        Bucket="example-bucket",
        CreateBucketConfiguration={"LocationConstraint": "eu-west-3"},
    )
    event = {"detail": {"findings": [{
        "AwsAccountId": "123456789012",
        "Resources": [{
            "Type": "AwsS3Bucket",
            "Id": "arn:aws:s3:::example-bucket",
        }],
    }]}}
    result = lambda_handler(
        event,
        None,
        client,
        expected_account_id="123456789012",
    )

    assert result == {
        "status": "remediated",
        "remediated_buckets": ["example-bucket"],
    }
    configuration = client.get_public_access_block(Bucket="example-bucket")[
        "PublicAccessBlockConfiguration"
    ]
    assert configuration == {
        "BlockPublicAcls": True,
        "IgnorePublicAcls": True,
        "BlockPublicPolicy": True,
        "RestrictPublicBuckets": True,
    }


def test_refuses_finding_without_account_id():
    class FakeS3:
        def put_public_access_block(self, **kwargs):
            raise AssertionError("S3 must not be called when finding account is missing")

    event = {"detail": {"findings": [{
        "Resources": [{"Type": "AwsS3Bucket", "Id": "arn:aws:s3:::example-bucket"}],
    }]}}
    with pytest.raises(ValueError, match="cross-account"):
        lambda_handler(event, None, FakeS3(), expected_account_id="123456789012")


def test_refuses_mixed_account_findings_before_any_s3_write():
    class FakeS3:
        def __init__(self):
            self.calls = []

        def put_public_access_block(self, **kwargs):
            self.calls.append(kwargs)

    client = FakeS3()
    event = {"detail": {"findings": [
        {
            "AwsAccountId": "123456789012",
            "Resources": [{"Type": "AwsS3Bucket", "Id": "arn:aws:s3:::first-bucket"}],
        },
        {
            "AwsAccountId": "999999999999",
            "Resources": [{"Type": "AwsS3Bucket", "Id": "arn:aws:s3:::second-bucket"}],
        },
    ]}}
    with pytest.raises(ValueError, match="cross-account"):
        lambda_handler(event, None, client, expected_account_id="123456789012")
    assert client.calls == []


def test_propagates_partial_s3_api_failure_without_claiming_full_success():
    class FakeS3:
        def __init__(self):
            self.calls = []

        def put_public_access_block(self, **kwargs):
            self.calls.append(kwargs["Bucket"])
            if kwargs["Bucket"] == "second-bucket":
                raise RuntimeError("simulated S3 API failure")

    client = FakeS3()
    event = {"detail": {"findings": [{
        "AwsAccountId": "123456789012",
        "Resources": [
            {"Type": "AwsS3Bucket", "Id": "arn:aws:s3:::first-bucket"},
            {"Type": "AwsS3Bucket", "Id": "arn:aws:s3:::second-bucket"},
        ],
    }]}}
    with pytest.raises(RuntimeError, match="simulated S3 API failure"):
        lambda_handler(event, None, client, expected_account_id="123456789012")
    assert client.calls == ["first-bucket", "second-bucket"]

