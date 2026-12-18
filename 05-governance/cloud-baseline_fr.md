[Read in English](cloud-baseline_en.md) | Version Française

# Politique de référence de sécurité cloud

## 1. Objectif et périmètre
Cette base définit les exigences minimales de sécurité approuvées par l'organisation pour les comptes et ressources AWS relevant du périmètre. Elle alimente les politiques AWS Config et CSPM. L'applicabilité des contrôles, les dérogations et leur application doivent être évaluées selon la charge de travail, la classification des données, la conception du service et les contraintes opérationnelles. Un constat de configuration ne constitue pas automatiquement un incident de sécurité ; il doit être qualifié selon les processus de gestion des incidents et des risques.

## 2. Contrôles de référence

### Stockage (S3)
- **Chiffrement :** activer le chiffrement par défaut des buckets. Choisir SSE-S3 ou SSE-KMS selon la classification des données, les exigences de contrôle des clés et la conception du service.
- **Accès public :** bloquer l'accès public par défaut au niveau du compte et du bucket. Tout service public approuvé doit utiliser un modèle de publication documenté, avec responsable nommé, dérogation explicite, mesures compensatoires et date d'expiration ou de revue.
- **Journalisation :** activer la journalisation des accès ou un mécanisme d'audit équivalent pour les buckets sensibles et critiques pour l'activité, selon la couverture et la conservation requises.

### Gestion des identités et des accès (IAM)
- **MFA :** exiger le MFA pour l'utilisateur root et les identités humaines, en privilégiant des méthodes résistantes à l'hameçonnage lorsqu'elles sont prises en charge et proportionnées.
- **Clés d'accès :** privilégier l'accès fédéré via IAM Identity Center ou un fournisseur d'identité approuvé. Si des clés d'accès sont exceptionnellement nécessaires, désigner un responsable, limiter les permissions, stocker les clés de manière sécurisée, les renouveler ou les faire expirer selon la politique et surveiller leur utilisation.
- **Authentification :** appliquer une politique documentée de mots de passe et d'authentification conforme aux recommandations actuelles du fournisseur d'identité. Ne pas s'appuyer sur des règles arbitraires de composition comme substitut au MFA, à la détection des mots de passe compromis et à une authentification sécurisée.

### Réseau (VPC)
- **Flow Logs :** activer les VPC Flow Logs pour les comptes et charges de travail selon les risques, les besoins d'investigation, de supervision et de conservation. Documenter les dérogations approuvées et les coûts associés.
- **Groupes de sécurité :** interdire par défaut les accès entrants non restreints depuis 0.0.0.0/0 ou ::/0 vers les ports d'administration tels que SSH et RDP, sauf dérogation justifiée, approuvée, strictement limitée et temporaire.

### Journalisation et surveillance
- **CloudTrail :** activer un trail multi-région approuvé par l'organisation et protéger l'archive des journaux contre toute modification ou suppression non autorisée. Inclure les événements de données pertinents selon les risques et les coûts.
- **GuardDuty :** activer GuardDuty dans les comptes de production lorsque cela est pris en charge par l'architecture de sécurité AWS de l'organisation, avec administration déléguée et qualification des constats.

## 3. Application et remédiation
Les constats CSPM doivent être qualifiés selon l'exposition, la sensibilité des données, la criticité des actifs, l'exploitabilité et la finalité métier. La remédiation automatisée n'est autorisée que pour des cas préapprouvés et bien compris, avec permissions minimales, vérification des dérogations, préservation des preuves, idempotence, vérification du résultat et retour arrière. Les changements ambigus ou susceptibles de perturber le service nécessitent une approbation humaine.

Les violations répétées ou significatives sont escaladées selon le processus de gouvernance des risques et de la sécurité. La suspension de l'accès d'un ingénieur n'est pas une réponse automatique ; toute restriction doit être autorisée, proportionnée, documentée et accompagnée d'un plan de continuité.

*Cette base constitue un modèle de gouvernance. Valider les paramètres propres aux services, les coûts, les dérogations et les preuves de mise en œuvre avant de l'adopter comme standard à l'échelle de l'organisation.*
