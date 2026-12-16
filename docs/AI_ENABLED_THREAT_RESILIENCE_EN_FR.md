## English
Extend posture checks to identity/control-plane threats, public exposure, logging tampering, workload compromise, key misuse and backup deletion. Map each finding to affected service, exploit path, owner, severity rationale, remediation, verification and residual risk.

Add controls for centralised immutable logs, organisation-level guardrails, short-lived roles, restricted egress, key rotation, backup isolation and recovery in a clean environment. A remediation bot must fail closed, validate account and resource identity, use narrowly scoped permissions and produce an auditable action record. Test destructive actions only in a sandbox.

## Français
Étendre les contrôles de posture aux menaces sur les identités et le plan de contrôle, à l'exposition publique, à l'altération des journaux, à la compromission des workloads, à l'abus de clés et à la suppression des sauvegardes. Relier chaque constat au service, chemin d'exploitation, responsable, justification de sévérité, correction, vérification et risque résiduel.

Ajouter des journaux centralisés et immuables, des garde-fous organisationnels, des rôles temporaires, la restriction des flux sortants, la rotation des clés, l'isolation des sauvegardes et une restauration en environnement sain. Un bot de remédiation doit échouer de manière sécurisée, vérifier compte et ressource, utiliser des permissions minimales et journaliser chaque action.

## Cloud remediation assurance | EN / FR

### English
For every automated remediation, retain triggering evidence, validated account/resource identity, policy decision, least-privilege role, approval where required, action log, before/after state and rollback path. Destructive tests belong only in a sandbox. Verify clean-room recovery and immutable logging independently.

### Français
Pour chaque remédiation automatisée, conserver la preuve déclencheuse, l'identité validée du compte/ressource, la décision de politique, le rôle à privilèges minimaux, l'approbation requise, le journal d'action, l'état avant/après et le retour arrière. Les tests destructifs sont réservés au bac à sable. Vérifier indépendamment la restauration en environnement sain et les journaux immuables.
