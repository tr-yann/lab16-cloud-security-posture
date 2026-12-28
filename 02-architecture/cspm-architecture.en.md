[Lire en Français](cspm-architecture_fr.md) | English Version

# Cloud Security Posture Management (CSPM) Architecture

## 1. Operating Model
A CSPM capability combines three controlled stages:
1. **Detect:** Evaluate cloud resources against approved security baselines and configuration rules.
2. **Triage and alert:** Enrich findings with asset criticality, exposure, data classification and approved exceptions; route them to accountable owners.
3. **Remediate:** Apply a tested, reversible action where the risk and resource context justify automation. Otherwise create a tracked remediation task.

## 2. AWS-Native Components
- **AWS Config:** Records resource configuration and evaluates resources against managed or custom rules.
- **AWS Security Hub CSPM:** Aggregates supported security findings and evaluates controls against enabled standards. Findings from services such as GuardDuty and Inspector can be integrated; confirm the relevant integration and control coverage.
- **Amazon EventBridge:** Routes selected configuration-change or security-finding events to an approved workflow.
- **AWS Lambda:** Executes narrowly scoped remediation logic with least-privilege permissions, idempotency, logging and failure handling.

## 3. Controlled Remediation Workflow
1. An S3 bucket configuration changes and may permit public access.
2. AWS Config evaluates the relevant rule, such as `S3_BUCKET_PUBLIC_READ_PROHIBITED`, and records compliance status.
3. The finding is enriched with bucket purpose, data classification, account, region and approved exception status.
4. EventBridge routes the event to the remediation workflow.
5. The Lambda function validates the event, checks for an approved and unexpired exception, preserves evidence and selects a safe action.
6. Where the exposure is unauthorised and the action is approved, the function can block public access or remove the specific public ACL. It must not blindly delete bucket policies or disable an approved public website.
7. The workflow records the action, notifies the owner and verifies the resulting configuration. Failed or ambiguous cases are escalated for human review.

## 4. Safety Controls
- Prefer account- or organisation-level S3 Block Public Access and controlled publishing patterns such as CloudFront with origin access.
- Use dry-run and test accounts before production deployment.
- Keep an exception register with owner, business purpose, compensating controls and expiry date.
- Restrict Lambda permissions to the exact resources and actions required.
- Make remediation idempotent and reversible where possible; preserve the pre-change configuration.
- Do not treat every public-access finding as Critical without considering exposure, data sensitivity and business purpose.

This architecture is a design pattern. It does not claim that a live AWS account has been connected or remediated.
