[Read in English](context_en.md) | Version Française

# Contexte : Dérive de configuration dans le cloud

## Scénario
« HealthTech » est une organisation fictive exploitant un environnement AWS gouverné. Son socle de sécurité interdit par défaut les accès publics à S3. Une équipe de développement doit publier du contenu web statique approuvé et modifie la configuration du bucket en dehors du processus d'exception documenté.

## Risque
Une modification de configuration peut exposer involontairement une sauvegarde contenant des dossiers sensibles. L'accessibilité publique, l'exposition d'objets et l'accès effectif aux données sont des questions distinctes ; des preuves doivent être recueillies avant d'affirmer que des dossiers ont été consultés ou divulgués.

## Contexte réglementaire et conformité
- **ISO/IEC 27001:2022, A.8.9 :** gestion de la configuration.
- **NIS2, article 21, paragraphe 2, point e) :** acquisition, développement et maintenance sécurisés, y compris le traitement et la divulgation des vulnérabilités, lorsque l'entité entre dans le champ d'application. Le point b) de l'article 21 concerne le traitement des incidents ; ne pas citer l'article 21 de manière générique comme une obligation spécifique de détection des dérives cloud.
- **DORA, article 10 :** mécanismes de détection des activités anormales, lorsque l'organisation est une entité financière relevant du champ de DORA. L'article 9 concerne la protection et la prévention.

## Critères de réussite
1. **Détection des dérives :** détecter une modification créant un accès public dans le délai de supervision défini (cinq minutes constituent un objectif à valider, et non un niveau de service garanti).
2. **Remédiation sûre :** bloquer ou corriger automatiquement une exposition clairement non autorisée lorsque l'action est sûre et réversible. Préserver les preuves et alerter un responsable ; ne pas supprimer aveuglément un accès nécessaire à un service public approuvé.
3. **Gestion des exceptions :** exiger une approbation documentée et limitée dans le temps pour tout contenu public légitime. Privilégier des schémas de publication contrôlés, tels que CloudFront avec accès à l'origine et S3 Block Public Access, plutôt qu'un accès public direct au bucket.

Il s'agit d'un scénario de lab et non de la preuve qu'une violation réelle de données de patients s'est produite.
