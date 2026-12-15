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
        {"Resources": [{"Type": "AwsS3Bucket", "Id": "arn:aws:s3:::example-bucket"}]}
    ]}}
    result = lambda_handler(event, None, client)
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
