[Lire en Français](context_fr.md) | English Version

# Context: Configuration Drift in the Cloud

## Scenario
"HealthTech" is a fictional organisation operating a governed AWS environment. Its baseline prohibits public S3 access by default. A development team needs to publish approved static website content and changes the bucket configuration outside the documented exception process.

## Risk
A configuration change may unintentionally expose a backup containing sensitive records. Public accessibility, object exposure and actual data access are separate questions; evidence must be collected before claiming that records were accessed or disclosed.

## Regulatory and Compliance Context
- **ISO/IEC 27001:2022 A.8.9:** Configuration management.
- **NIS2 Article 21(2)(e):** Secure acquisition, development and maintenance, including vulnerability handling and disclosure, where the entity is in scope. Article 21(2)(b) addresses incident handling; do not cite Article 21 generically as a specific cloud-drift detection mandate.
- **DORA Article 10:** Detection mechanisms for anomalous activities, where the organisation is a financial entity within DORA's scope. Article 9 addresses protection and prevention.

## Success Criteria
1. **Drift Detection:** Detect a change that creates public access within the defined monitoring objective (five minutes is a target to validate, not a guaranteed service level).
2. **Safe Remediation:** Automatically block or remediate clearly unauthorised exposure where the action is safe and reversible. Preserve evidence and alert an owner; do not blindly remove access needed by an approved public service.
3. **Exception Management:** Require a documented, time-limited approval for legitimate public content. Prefer controlled publishing patterns such as CloudFront with origin access and S3 Block Public Access over direct public bucket access.

This is a lab scenario, not evidence that a real patient-data breach occurred.
