# Lab 16: Cloud Security Posture Management (CSPM)

[English](#english-version) | [Français](#french-version)

<a id="english-version"></a>

English Version (Scroll down for French Version)

## Business Problem
In this fictional scenario, an organisation's AWS baseline is assumed to have been deployed (see Lab 2). A later configuration change exposes an S3 bucket publicly. The CISO needs a monitoring design to detect configuration drift and assess whether controlled remediation is appropriate before the exposure is exploited.

## Automated remediation acceptance

CI exercises the Lambda handler against a Moto-backed S3 API using the AWS SDK. It verifies the complete Block Public Access request and the account guard without using AWS credentials or changing a real account. This is an SDK/service-contract test, not a live AWS deployment test.

## Deployment boundary

The remediation handler is deliberately single-account. It compares each Security Hub finding's AWS account ID with EXPECTED_AWS_ACCOUNT_ID, or obtains the execution account from STS when the variable is not set. Cross-account findings are rejected; central Security Hub deployments must use a separately reviewed assume-role design rather than reusing this single-account function.

The execution role should be restricted to the required S3 public-access-block actions on approved bucket resources. Do not grant broad S3 administration merely to make remediation succeed.

## Key Features
- **Configuration Drift Simulation:** A sanitized synthetic JSON fixture representing a deliberately drifted S3 configuration; it is not a live Terraform state file.
- **Remediation workflow:** A single-account Lambda handler and synthetic fixture demonstrate controlled remediation logic. Any real deployment requires reviewed event wiring, least-privilege IAM, an authoritative exception check and environment-specific testing.
- **Security Hub Integration:** How to aggregate findings into a single dashboard.
- **Governance:** The process for handling exceptions when a developer intentionally deviates from the baseline.

## Repository Structure
- `01-context/`: The configuration drift scenario.
- `02-architecture/`: The CSPM architecture (Detect, Alert, Remediate).
- `03-implementation/`: A synthetic JSON drift fixture and the Python remediation bot.
- `04-operations/`: The runbook for handling drift alerts.
- `05-governance/`: The Cloud Security Baseline definition.

---

<details>
<summary><b>Cliquez ici pour lire la version française</b></summary>

<br>

<a id="french-version"></a>
# Lab 16 : Gestion de la Posture de Sécurité Cloud (CSPM)

## Le Problème Métier
Dans ce scénario fictif, on suppose que la base AWS de l’organisation a été déployée (voir Lab 2). Une modification ultérieure de configuration expose publiquement un bucket S3. Le RSSI a besoin d’une conception de surveillance permettant de détecter cette dérive et d’évaluer si une remédiation contrôlée est appropriée avant l’exploitation de l’exposition.

## Validation automatisée de la remédiation

La CI exerce le gestionnaire Lambda contre une API S3 simulée par Moto au moyen du SDK AWS. Elle vérifie la requête complète Block Public Access et le contrôle de compte sans identifiants AWS ni modification d'un compte réel. Il s'agit d'un test du contrat SDK/service, et non d'un test de déploiement AWS réel.

## Limites de déploiement

Le gestionnaire de remédiation est volontairement limité à un seul compte. Il compare l'identifiant du compte AWS de chaque constat Security Hub à EXPECTED_AWS_ACCOUNT_ID ou obtient le compte d'exécution via STS si la variable n'est pas définie. Les constats inter-comptes sont rejetés ; un déploiement Security Hub centralisé exige une architecture assume-role distincte et revue.

Le rôle d'exécution doit être limité aux actions S3 Block Public Access nécessaires sur les buckets approuvés. Ne pas accorder de privilèges d'administration S3 étendus pour faire réussir la remédiation.

## Fonctionnalités clés
- **Simulation de dérive de configuration :** une fixture JSON synthétique et assainie représentant une configuration S3 volontairement dérivée ; ce n'est pas un état Terraform réel.
- **Workflow de remédiation :** un gestionnaire Lambda limité à un compte et une fixture synthétique démontrent une logique de remédiation contrôlée. Tout déploiement réel exige un câblage événementiel revu, des permissions IAM minimales, une vérification d'exception faisant autorité et des tests propres à l'environnement.
- **Intégration Security Hub :** Comment agréger les résultats dans un tableau de bord unique.
- **Gouvernance :** Le processus de gestion des exceptions lorsqu'un développeur s'écarte intentionnellement de la base.

## Structure du Répertoire
- `01-context/` : Le scénario de dérive de configuration.
- `02-architecture/` : L'architecture CSPM (Détecter, Alerter, Remédier).
- `03-implementation/` : La fixture JSON synthétique de dérive et le bot de remédiation Python.
- `04-operations/` : Le runbook pour la gestion des alertes de dérive.
- `05-governance/` : La définition de la Base de Sécurité Cloud.

</details>

## Advanced threat and resilience assurance / Assurance des menaces et de la résilience

- [Advanced threat and resilience assurance (EN/FR)](docs/ADVANCED_THREAT_AND_RESILIENCE_ASSURANCE_EN_FR.md)


## Governance and assurance work product / Livrable de gouvernance et d'assurance

- [cloud posture exception and remediation governance (EN/FR)](05-governance/cloud-posture-exception-and-remediation-governance_en_fr.md)
