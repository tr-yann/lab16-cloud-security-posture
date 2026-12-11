[🇫🇷 Lire en Français](drift-runbook_fr.md) | 🇬🇧 English Version

# Runbook: Configuration Drift Response

## 1. Automated Remediation (Default)
- **Trigger:** An AWS Config rule detects a deviation (e.g., an S3 bucket made public).
- **Action:** The Lambda remediation bot automatically reverts the configuration within 5 minutes.
- **Notification:** A Slack message is sent to the engineering channel: *"Bucket X was made public. It has been automatically reverted. Please review the Cloud Baseline Policy."*

## 2. Manual Review (When Automation Fails)
- **Trigger:** The Lambda function fails (e.g., due to a permissions error), or the resource cannot be modified automatically.
- **Action:** A P2 (High) ticket is automatically created in Jira. The Cloud Security team must investigate within 1 hour.
- **Steps:**
  1. Log into the AWS Console with read-only access.
  2. Identify the resource and the current configuration.
  3. Manually apply the secure configuration (following the Cloud Baseline).
  4. Investigate why the automated fix failed and update the IAM role for the Lambda function.

## 3. Exception Process
- **Trigger:** A developer *intentionally* needs a configuration that deviates from the baseline (e.g., a public S3 bucket for static web hosting).
- **Action:** The developer must submit an Exception Request.
- **Approval:** The CISO must approve the exception.
- **put in placeation:** The developer must add a specific tag to the resource: `Exception-Approved: <Ticket-ID>`. The AWS Config rule is programmed to ignore any resource with this tag.
- **Review:** All exceptions are reviewed quarterly. If the business justification is no longer valid, the exception is revoked.
