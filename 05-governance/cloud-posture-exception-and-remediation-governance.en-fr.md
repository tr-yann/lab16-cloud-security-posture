# Cloud posture exception and remediation governance

**Status:** Illustrative governance artefact. The sample remediation code and fixtures are not a production deployment.

## Control ownership
Cloud platform team owns baseline implementation and telemetry; workload owner owns workload configuration and business impact; security defines policy and monitors exposure; change authority approves material exceptions; risk owner accepts residual business risk.

## Finding lifecycle
Detect, validate and classify the affected resource and business service. Notify the accountable owner, contain or remediate, independently verify, then close or approve a time-bound exception. Preserve the original finding, remediation action and verification evidence.

## Exception record
Resource and account; control baseline; reason for deviation; business owner; exposure and impact; compensating controls; approval; expiry; review date; rollback or remediation plan.

## Safe remediation guardrails
- Confirm account, region, resource identity and environment.
- Use least-privilege permissions scoped to approved resources.
- Apply idempotent changes and retain before/after evidence.
- Include dry-run or staged rollout where supported.
- Fail closed on ambiguous ownership or unsupported event types.
- Provide rollback and alerting; do not silently suppress failures.
- Require human approval for changes with material service or data impact.

## Metrics
Findings by severity and age; mean time to acknowledge and remediate; recurrence; exception age; false-positive rate; remediation failure rate; percentage independently verified.

## Assurance questions
Are exceptions checked before remediation? Is the execution scope constrained? Are cross-account paths explicitly designed and reviewed? Is the remediation action tested against representative fixtures? Can an auditor reconstruct why a change occurred?


---

# Gouvernance des dérogations et remédiations de posture cloud

**Statut :** livrable de gouvernance illustratif. Le code de remédiation et les jeux de données d'exemple ne constituent pas un déploiement en production.

## Responsabilité des contrôles
L'équipe plateforme cloud est responsable de la mise en œuvre du socle et de la télémétrie ; le propriétaire de la charge de travail est responsable de sa configuration et de son impact métier ; la sécurité définit la politique et surveille l'exposition ; l'autorité de changement approuve les dérogations significatives ; le propriétaire du risque accepte le risque métier résiduel.

## Cycle de vie d'un constat
Détecter, valider et classifier la ressource et le service métier. Notifier le responsable, contenir ou corriger, vérifier indépendamment, puis clôturer ou approuver une dérogation limitée dans le temps. Conserver le constat initial, l'action de remédiation et la preuve de vérification.

## Fiche de dérogation
Ressource et compte ; socle de contrôle ; motif de l'écart ; propriétaire métier ; exposition et impact ; mesures compensatoires ; approbation ; échéance ; date de revue ; plan de retour arrière ou de correction.

## Garde-fous de remédiation
- Confirmer compte, région, identité de la ressource et environnement.
- Utiliser des permissions minimales limitées aux ressources approuvées.
- Appliquer des changements idempotents et conserver les preuves avant/après.
- Prévoir une simulation ou un déploiement progressif lorsque possible.
- Refuser par défaut en cas de responsabilité ambiguë ou d'événement non pris en charge.
- Prévoir retour arrière et alertes ; ne pas masquer silencieusement les échecs.
- Exiger une approbation humaine pour les changements ayant un impact significatif sur les services ou les données.

## Indicateurs
Constats par gravité et ancienneté ; délai moyen de prise en charge et de correction ; récurrence ; ancienneté des dérogations ; taux de faux positifs ; échecs de remédiation ; part des corrections vérifiées indépendamment.

## Questions d'assurance
Les dérogations sont-elles vérifiées avant remédiation ? Le périmètre d'exécution est-il restreint ? Les accès inter-comptes sont-ils explicitement conçus et revus ? L'action est-elle testée sur des jeux représentatifs ? Un auditeur peut-il reconstituer la justification d'un changement ?


## Cryptographic posture and trust-service drift

Extend cloud posture monitoring to relevant certificate and cryptographic configuration where the platform exposes reliable signals: certificate expiry and issuer changes, TLS policy and protocol versions, public-key algorithm and parameter support, cloud key-management configuration, key rotation status, workload identity certificates and trust-policy changes. Assign service owners and define alert thresholds before enabling automated action. A finding should trigger validation and risk-based change control, not automatic certificate replacement or key rotation. Coordinate trust-root transitions with application owners and providers; test dependent services, rollback and outage impact. Track vendor roadmap evidence and cryptographic agility separately from the configuration-compliance score.
