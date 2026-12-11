[🇫🇷 Lire en Français](cspm-architecture_fr.md) | 🇬🇧 English Version

# Cloud Security Posture Management (CSPM) Architecture

## 1. The Three Pillars of CSPM
A robust CSPM solution requires three continuous stages:
1. **Detect:** Continuously scan the cloud environment for deviations from the security baseline.
2. **Alert:** Notify the security team (e.g., via Slack or SIEM) when a deviation is found.
3. **Remediate:** Automatically fix the deviation, or provide a one-click fix for the engineer.

## 2. The AWS Native Stack
Instead of buying a third-party tool, we will build a CSPM using native AWS services:
- **AWS Config:** Evaluates your resources against desired configurations (rules).
- **AWS Security Hub:** Aggregates findings from AWS Config, GuardDuty, and Inspector into a single dashboard. It also maps findings to compliance frameworks (CIS, PCI-DSS, NIST).
- **AWS EventBridge:** Listens for Security Hub findings and triggers an action.
- **AWS Lambda:** The serverless compute engine that runs the Python remediation script.

## 3. The Remediation Workflow
1. An engineer accidentally makes an S3 bucket public.
2. **AWS Config Rule** (`S3_BUCKET_PUBLIC_READ_PROHIBITED`) detects the change.
3. **Security Hub** receives the finding and flags it as "CRITICAL".
4. **EventBridge** captures the Security Hub finding and routes it.
5. **Lambda** is triggered. It reads the bucket name from the EventBridge event, calls the AWS SDK (Boto3), and removes the public ACL.
6. **Lambda** sends a message to the engineer's Slack channel: *"Your bucket was made public. I fixed it automatically. Please use the approved CloudFront pattern for public websites."*