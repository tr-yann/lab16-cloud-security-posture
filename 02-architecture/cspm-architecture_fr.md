[🇬🇧 Read in English](cspm-architecture_en.md) | 🇫🇷 Version Française

# Architecture de Gestion de la Posture de Sécurité Cloud (CSPM)

## 1. Les Trois Piliers du CSPM
Une solution CSPM solide nécessite trois étapes continues :
1. **Détecter :** Scanner en permanence l'environnement cloud pour détecter les écarts par rapport à la base de sécurité.
2. **Alerter :** Notifier l'équipe de sécurité (ex: via Slack ou le SIEM) lorsqu'un écart est trouvé.
3. **Remédier :** Corriger automatiquement l'écart, ou fournir un correctif en un clic pour l'ingénieur.

## 2. La Stack Native AWS
Au lieu d'acheter un outil tiers, nous allons construire un CSPM en utilisant les services AWS natifs :
- **AWS Config :** Évalue vos ressources par rapport aux configurations souhaitées (règles).
- **AWS Security Hub :** Agrège les résultats d'AWS Config, GuardDuty et Inspector dans un tableau de bord unique. Il mappe également les résultats aux frameworks de conformité (CIS, PCI-DSS, NIST).
- **AWS EventBridge :** Écoute les résultats de Security Hub et déclenche une action.
- **AWS Lambda :** Le moteur de calcul serverless qui exécute le script de remédiation Python.

## 3. Le Workflow de Remédiation
1. Un ingénieur rend accidentellement un bucket S3 public.
2. La **Règle AWS Config** (`S3_BUCKET_PUBLIC_READ_PROHIBITED`) détecte le changement.
3. **Security Hub** reçoit le résultat et le signale comme "CRITIQUE".
4. **EventBridge** capture le résultat de Security Hub et le route.
5. **Lambda** est déclenché. Il lit le nom du bucket à partir de l'événement EventBridge, appelle le SDK AWS (Boto3) et supprime l'ACL publique.
6. **Lambda** envoie un message sur le canal Slack de l'ingénieur : *"Votre bucket a été rendu public. Je l'ai corrigé automatiquement. Veuillez utiliser le modèle CloudFront approuvé pour les sites web publics."*
