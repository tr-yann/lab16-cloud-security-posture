import boto3
import json
import os

def lambda_handler(event, context):
    """
    Triggered by EventBridge when Security Hub finds a public S3 bucket.
    This function automatically removes the public ACL.
    """
    
    print("Received event: " + json.dumps(event, indent=2))
    
    # Extract the S3 bucket name from the EventBridge event
    try:
        # The detailed finding is in the 'detail' section of the event
        finding = event['detail']['findings'][0]
        
        # Look for the S3 bucket resource in the finding
        resources = finding['Resources']
        bucket_name = None
        
        for resource in resources:
            if resource['Type'] == 'AwsS3Bucket':
                bucket_name = resource['Id'].split(':')[-1]
                break
                
        if not bucket_name:
            print("No S3 bucket found in the event.")
            return

        print(f"ALERT: Public S3 bucket detected: {bucket_name}")
        
        # Remediate the bucket
        s3 = boto3.client('s3')
        
        # 1. Block public access
        s3.put_public_access_block(
            Bucket=bucket_name,
            PublicAccessBlockConfiguration={
                'BlockPublicAcls': True,
                'IgnorePublicAcls': True,
                'BlockPublicPolicy': True,
                'RestrictPublicBuckets': True
            }
        )
        print(f"SUCCESS: Applied Public Access Block to {bucket_name}")
        
        # 2. Remove any public ACLs
        s3.put_bucket_acl(
            Bucket=bucket_name,
            ACL='private'
        )
        print(f"SUCCESS: Reset ACL to private for {bucket_name}")
        
        # Note: In a real environment, you would also send a Slack/Teams notification here.
        
    except Exception as e:
        print(f"ERROR: Failed to remediate bucket. Reason: {str(e)}")
        # Optionally, escalate to a human if the automated fix fails.

if __name__ == "__main__":
    # Mock event for local testing
    mock_event = {
        "detail": {
            "findings": [
                {
                    "Resources": [
                        {
                            "Type": "AwsS3Bucket",
                            "Id": "arn:aws:s3:::lab16-public-bucket"
                        }
                    ]
                }
            ]
        }
    }
    lambda_handler(mock_event, None)