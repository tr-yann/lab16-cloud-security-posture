[🇬🇧 Read in English](context_en.md) | 🇫🇷 Version Française

# Contexte : Dérive de Configuration dans le Cloud

## Le Scénario
"HealthTech" a déployé un environnement AWS sécurisé il y a six mois. La base de référence exigeait qu'aucun bucket S3 ne puisse être public. Cependant, une équipe de développement avait besoin d'héberger un site web public pour une campagne marketing. Au lieu d'ouvrir un ticket, ils se sont connectés à la console AWS, ont changé l'ACL du bucket en "public-read" et ont téléchargé les fichiers.

## La Menace
Le site marketing contenait un script qui exposait accidentellement un fichier de sauvegarde de base de données contenant des dossiers de patients. Le bucket S3 ouvert a été indexé par un moteur de recherche.

## Contraintes Réglementaires et de Conformité
- **ISO 27001 A.8.9 :** Gestion de la configuration.
- **NIS2 Article 21 :** Exige des mesures techniques pour détecter et répondre aux vulnérabilités.
- **DORA Article 9 :** Exige une surveillance continue des systèmes TIC.

## Critères de Succès
1. **Détection de Dérive :** Le système doit détecter en moins de 5 minutes qu'un bucket S3 a été rendu public.
2. **Remédiation Automatisée :** Le système doit automatiquement rétablir l'ACL du bucket à "private" sans intervention humaine.
3. **Gestion des Exceptions :** Si une équipe a *légitimement* besoin d'un bucket public (ex: pour l'hébergement statique), elle doit pouvoir déposer une exception que le système automatisé respectera.
