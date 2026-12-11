[🇫🇷 Lire en Français](cloud-baseline_fr.md) | 🇬🇧 English Version

# Cloud Security Baseline Policy

## 1. Purpose
This document defines the mandatory security configurations for all AWS resources. It is the "source of truth" for the AWS Config rules and the CSPM system. Any deviation is considered a security incident.

## 2. Mandatory Controls

### Storage (S3)
- **Encryption:** All buckets must have default encryption enabled (AES-256 or AWS KMS).
- **Public Access:** Block Public Access must be enabled at the account level and the bucket level. No bucket can be public unless it has an approved exception tag.
- **Logging:** Server access logging must be enabled for all buckets containing sensitive data.

### Identity and Access Management (IAM)
- **MFA:** MFA must be enforced for the root account and all human users.
- **Access Keys:** No long-lived access keys for human users. Use IAM Identity Center (SSO).
- **Password Policy:** Minimum 14 characters, requiring symbols and numbers.

### Network (VPC)
- **Flow Logs:** VPC Flow Logs must be enabled for all VPCs to capture network traffic.
- **Security Groups:** No Security Group can allow ingress from `0.0.0.0/0` on port 22 (SSH) or port 3389 (RDP).

### Logging and Monitoring
- **CloudTrail:** Must be enabled in all regions.
- **GuardDuty:** Must be enabled in all accounts.

## 3. Enforcement
Violations of this baseline will be automatically remediated by the CSPM Lambda bot. Repeated violations will be escalated to the CISO and may result in the temporary suspension of the engineer's AWS console access.
