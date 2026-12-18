[Lire en Français](cloud-baseline_fr.md) | English Version

# Cloud Security Baseline Policy

## 1. Purpose and scope
This baseline defines the organisation's approved minimum security expectations for AWS accounts and resources in scope. It informs AWS Config and CSPM policies. Control applicability, exceptions and enforcement must be assessed against the workload, data classification, service design and operational requirements. A configuration finding is not automatically a security incident; triage and classify it using the incident and risk-management processes.

## 2. Baseline controls

### Storage (S3)
- **Encryption:** Enable default encryption for buckets. Select SSE-S3 or SSE-KMS according to data classification, key-control requirements and service design.
- **Public access:** Block public access by default at account and bucket level. Any approved public service must use a documented publishing pattern, named owner, explicit exception, compensating controls and expiry/review date.
- **Logging:** Enable access logging or an equivalent audit mechanism for sensitive and business-critical buckets, considering the required coverage and retention.

### Identity and access management (IAM)
- **MFA:** Require MFA for the root user and human identities, using phishing-resistant methods where supported and proportionate.
- **Access keys:** Prefer federated access through IAM Identity Center or an approved identity provider. Where access keys are exceptionally required, assign an owner, restrict permissions, store them securely, rotate or expire them according to policy, and monitor their use.
- **Authentication:** Apply a documented password and authentication policy consistent with the identity provider's current security guidance. Do not rely on arbitrary composition rules as a substitute for MFA, compromised-password screening and secure authentication.

### Network (VPC)
- **Flow Logs:** Enable VPC Flow Logs for accounts and workloads according to risk, investigation, monitoring and retention requirements. Document approved exceptions and associated costs.
- **Security groups:** Prohibit unrestricted ingress from 0.0.0.0/0 or ::/0 to administrative ports such as SSH and RDP unless a narrowly scoped, time-limited and approved exception is justified.

### Logging and monitoring
- **CloudTrail:** Enable an organisation-approved multi-region trail and protect the log archive against unauthorised modification or deletion. Include relevant data events based on risk and cost.
- **GuardDuty:** Enable GuardDuty in production accounts where supported by the organisation's AWS security architecture, with delegated administration and findings triage.

## 3. Enforcement and remediation
CSPM findings must be triaged according to exposure, data sensitivity, asset criticality, exploitability and business purpose. Automated remediation is permitted only for pre-approved, well-understood cases with least-privilege permissions, exception checks, evidence preservation, idempotency, verification and rollback. Ambiguous or potentially disruptive changes require human approval.

Repeated or material violations are escalated through the accountable risk and security governance process. Suspending an engineer's access is not an automatic response; any access restriction must be authorised, proportionate, documented and supported by a continuity plan.

*This baseline is a governance template. Validate service-specific settings, costs, exceptions and implementation evidence before adopting it as an organisation-wide standard.*
