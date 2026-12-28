[Lire en Français](drift-runbook_fr.md) | English Version

# Runbook: Cloud Configuration Drift Response

## 1. Scope and trigger
This runbook describes the response to a CSPM or AWS Config finding. A finding is a signal for triage, not proof of data access or a reportable incident. Confirm the account, region, resource, finding source, timestamp and approved baseline.

## 2. Triage and safe containment
1. Validate whether the resource is actually exposed and whether the configuration is authorised.
2. Check the resource owner, business purpose, data classification, dependencies and any approved, current exception.
3. Preserve the finding, resource policy/ACL, configuration history, relevant CloudTrail events and before-state evidence.
4. Assess the impact of changing the configuration. Do not remove access required by an approved public service or make a disruptive change without the relevant owner.
5. Where exposure is unauthorised and the corrective action is pre-approved, narrow in scope, reversible and safe, invoke the tested remediation. Otherwise obtain human approval.

## 3. Remediation workflow
- The Lambda handler must validate the event schema, account ID, region, resource identity and expected state before acting.
- The exception register must be checked for approval, owner, scope and expiry. A tag alone must not be trusted as proof of approval; validate it against an authoritative record where available.
- Use least-privilege permissions limited to the required resources and actions.
- Make actions idempotent, log the decision and preserve the pre-change configuration.
- Verify the resulting state and notify the accountable owner.
- On ambiguity, failure or unexpected impact, stop automation and escalate. Do not automatically widen IAM permissions to force success.

## 4. Manual review and escalation
Escalate to Cloud Security and the resource owner when the finding is ambiguous, affects a critical workload, may interrupt a service, or cannot be safely remediated. Record severity rationale, compensating controls, decision owner and due date. A P1/P2 label must follow the approved risk model, not the presence of a public-access finding alone.

## 5. Exception governance
An exception must have a documented business purpose, resource scope, owner, approver, compensating controls, creation date, expiry and review date. Reassess it when the workload or data classification changes. Do not allow a resource to be excluded from monitoring solely because it carries a user-editable tag.

## 6. Timing and assurance
A five-minute detection or remediation target is an internal objective to measure, not a guaranteed AWS service level. Record event time, detection time, decision time, action time and verification time. A successful lab run does not establish production effectiveness or regulatory compliance.