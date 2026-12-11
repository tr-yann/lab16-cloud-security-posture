[🇫🇷 Lire en Français](context_fr.md) | 🇬🇧 English Version

# Context: Configuration Drift in the Cloud

## The Scenario
"HealthTech" deployed a secure AWS environment six months ago. The baseline mandated that no S3 bucket could be public. However, a development team needed to host a public website for a marketing campaign. Instead of opening a ticket, they logged into the AWS console, changed the bucket ACL to "public-read", and uploaded the files.

## The Threat
The marketing site contained a script that accidentally exposed a database backup file containing patient records. The open S3 bucket was indexed by a search engine.

## Regulatory and Compliance Constraints
- **ISO 27001 A.8.9:** Configuration management.
- **NIS2 Article 21:** Requires technical measures to detect and respond to vulnerabilities.
- **DORA Article 9:** Requires continuous monitoring of ICT systems.

## Success Criteria
1. **Drift Detection:** The system must detect within 5 minutes that an S3 bucket has been made public.
2. **Automated Remediation:** The system must automatically revert the bucket ACL to "private" without human intervention.
3. **Exception Management:** If a team *legitimately* needs a public bucket (e.g., for static web hosting), they must be able to file an exception that the automated system will respect.
