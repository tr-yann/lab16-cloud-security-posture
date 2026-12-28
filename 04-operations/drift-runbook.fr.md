[Read in English](drift-runbook_en.md) | Version Française

# Runbook : réponse aux dérives de configuration cloud

## 1. Périmètre et déclencheur
Ce runbook décrit la réponse à un constat CSPM ou AWS Config. Un constat est un signal à qualifier, et non une preuve d'accès aux données ou d'incident déclarable. Confirmer le compte, la région, la ressource, la source du constat, l'horodatage et le socle approuvé.

## 2. Triage et confinement sûr
1. Vérifier si la ressource est réellement exposée et si la configuration est autorisée.
2. Examiner le responsable de la ressource, sa finalité métier, la classification des données, les dépendances et toute dérogation approuvée et en cours de validité.
3. Préserver le constat, la politique/ACL de la ressource, l'historique de configuration, les événements CloudTrail pertinents et les preuves de l'état antérieur.
4. Évaluer l'impact d'une modification de configuration. Ne pas supprimer un accès nécessaire à un service public approuvé ni effectuer un changement perturbateur sans le responsable concerné.
5. Lorsque l'exposition est non autorisée et que la correction est préapprouvée, strictement ciblée, réversible et sûre, déclencher la remédiation testée. Sinon, obtenir une approbation humaine.

## 3. Workflow de remédiation
- Le gestionnaire Lambda doit valider le schéma de l'événement, l'identifiant du compte, la région, l'identité de la ressource et l'état attendu avant toute action.
- Le registre des dérogations doit être vérifié quant à l'approbation, au responsable, au périmètre et à l'expiration. Un tag seul ne doit pas être considéré comme preuve d'approbation ; le valider auprès d'une source faisant autorité lorsque cela est possible.
- Utiliser des permissions minimales limitées aux ressources et actions nécessaires.
- Rendre les actions idempotentes, journaliser la décision et préserver la configuration antérieure.
- Vérifier l'état obtenu et notifier le responsable redevable.
- En cas d'ambiguïté, d'échec ou d'impact inattendu, arrêter l'automatisation et escalader. Ne pas élargir automatiquement les permissions IAM pour forcer la réussite.

## 4. Revue manuelle et escalade
Escalader vers la Sécurité Cloud et le responsable de la ressource lorsque le constat est ambigu, concerne une charge de travail critique, peut interrompre un service ou ne peut être corrigé en sécurité. Consigner la justification de gravité, les mesures compensatoires, le décideur et l'échéance. Une qualification P1/P2 doit suivre le modèle de risque approuvé, et non découler automatiquement d'un constat d'accès public.

## 5. Gouvernance des dérogations
Toute dérogation doit comporter une finalité métier documentée, le périmètre de la ressource, un responsable, un approbateur, des mesures compensatoires, une date de création, une expiration et une date de revue. La réévaluer lorsque la charge de travail ou la classification des données évolue. Ne pas exclure une ressource de la supervision au seul motif qu'elle porte un tag modifiable par l'utilisateur.

## 6. Délais et assurance
Un objectif de détection ou de remédiation de cinq minutes est un objectif interne à mesurer, et non un niveau de service AWS garanti. Consigner l'heure de l'événement, de la détection, de la décision, de l'action et de la vérification. Une exécution réussie du lab ne démontre ni l'efficacité en production ni la conformité réglementaire.