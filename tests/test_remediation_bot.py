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


def test_ignores_invalid_bucket_resource_names():
    event = {"detail": {"findings": [
        {"Resources": [{"Type": "AwsS3Bucket", "Id": "not-an-arn"}]}
    ]}}
    assert extract_bucket_names(event) == []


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
