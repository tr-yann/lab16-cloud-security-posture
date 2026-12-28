[Lire en Français](retrospective_fr.md) | English Version

# Retrospective: Lab 16

## What Worked Well
- **Native AWS services:** AWS Config and EventBridge illustrate one possible native-service design for posture monitoring. The lab does not establish comparative cost-effectiveness; that requires a workload-specific cost, coverage and operating-model comparison with alternatives.
- **Automated remediation:** The Lambda code illustrates a possible remediation path in a controlled environment. No production bucket change or time saving is claimed without dated execution evidence; remediation must preserve evidence, respect approved exceptions and fail safely.

## What I Would Do Differently
- **Terraform Deployment:** Instead of a mock event, I would deploy the Lambda function using Terraform to make the lab fully reproducible. 
- **Exception Management:** The exception process relies on tags. I would add a script that checks if the exception ticket is still open in Jira and automatically removes the tag if the ticket is closed.

## Residual Risks
- The Lambda function needs an IAM role with permissions to modify S3 buckets. If an attacker compromises the Lambda function, they could use that role to disrupt the environment.
- Automated remediation can sometimes break legitimate applications if the baseline is too strict. This is why the exception process is critical.

## Evidence and interpretation note

The architecture and scripts are design or sandbox material unless a dated run record demonstrates otherwise. Do not describe the capability as self-healing or claim that a bucket was automatically corrected without evidence from the deployed workflow. Remediation must respect approved public-service exceptions, preserve evidence and fail safely.
