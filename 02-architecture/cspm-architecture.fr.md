[Read in English](cspm-architecture_en.md) | Version Française

# Architecture de gestion de la posture de sécurité cloud (CSPM)

## 1. Modèle opérationnel
Une capacité CSPM combine trois étapes contrôlées :
1. **Détecter :** évaluer les ressources cloud au regard des référentiels de sécurité et règles de configuration approuvés.
2. **Qualifier et alerter :** enrichir les constats avec la criticité des actifs, leur exposition, la classification des données et les exceptions approuvées ; les transmettre aux responsables identifiés.
3. **Remédier :** appliquer une action testée et réversible lorsque le risque et le contexte de la ressource justifient l'automatisation. Dans les autres cas, créer une tâche de remédiation suivie.

## 2. Composants natifs AWS
- **AWS Config :** enregistre la configuration des ressources et les évalue au regard de règles gérées ou personnalisées.
- **AWS Security Hub CSPM :** agrège les constats de sécurité pris en charge et évalue les contrôles selon les standards activés. Les constats de services tels que GuardDuty et Inspector peuvent être intégrés ; vérifier les intégrations et la couverture des contrôles concernés.
- **Amazon EventBridge :** achemine les événements sélectionnés de changement de configuration ou de constat de sécurité vers un workflow approuvé.
- **AWS Lambda :** exécute une logique de remédiation strictement limitée, avec privilèges minimaux, idempotence, journalisation et gestion des erreurs.

## 3. Workflow de remédiation contrôlée
1. La configuration d'un bucket S3 est modifiée et peut autoriser un accès public.
2. AWS Config évalue la règle pertinente, telle que `S3_BUCKET_PUBLIC_READ_PROHIBITED`, et enregistre le statut de conformité.
3. Le constat est enrichi avec la finalité du bucket, la classification des données, le compte, la région et le statut des exceptions approuvées.
4. EventBridge transmet l'événement au workflow de remédiation.
5. La fonction Lambda valide l'événement, vérifie l'existence d'une exception approuvée et non expirée, préserve les preuves et sélectionne une action sûre.
6. Lorsque l'exposition est non autorisée et que l'action est approuvée, la fonction peut bloquer l'accès public ou supprimer l'ACL publique concernée. Elle ne doit pas supprimer aveuglément des politiques de bucket ni désactiver un site web public approuvé.
7. Le workflow consigne l'action, notifie le responsable et vérifie la configuration obtenue. Les cas en échec ou ambigus sont transmis pour revue humaine.

## 4. Contrôles de sécurité
- Privilégier S3 Block Public Access au niveau du compte ou de l'organisation et des modèles de publication contrôlés, tels que CloudFront avec accès à l'origine.
- Utiliser des environnements de test et un mode simulation avant tout déploiement en production.
- Tenir un registre des exceptions avec responsable, finalité métier, mesures compensatoires et date d'expiration.
- Limiter les permissions Lambda aux seules ressources et actions nécessaires.
- Rendre la remédiation idempotente et réversible lorsque possible ; préserver la configuration antérieure.
- Ne pas classer automatiquement tout constat d'accès public comme Critique sans tenir compte de l'exposition, de la sensibilité des données et de la finalité métier.

Cette architecture constitue un modèle de conception. Elle ne prétend pas qu'un compte AWS réel a été connecté ou remédié.
