[🇬🇧 Read in English](retrospective_en.md) | 🇫🇷 Version Française

# Retour d'Expérience : Lab 16

## Ce qui a bien fonctionné
- **Stack AWS Native :** L'utilisation d'AWS Config et EventBridge au lieu d'acheter un outil CSPM tiers prouve que vous pouvez construire des solutions de sécurité rentables. Cela montre aussi que vous comprenez comment les services AWS interagissent.
- **Remédiation Automatisée :** Le script Lambda démontre que la sécurité peut être "auto-réparatrice". En corrigeant automatiquement le bucket S3, l'équipe de sécurité économise des heures de travail manuel.

## Ce que je ferais différemment
- **Déploiement Terraform :** Au lieu d'un événement simulé, je déploierais la fonction Lambda en utilisant Terraform pour rendre le lab entièrement reproductible.
- **Gestion des Exceptions :** Le processus d'exception repose sur des tags. J'ajouterais un script qui vérifie si le ticket d'exception est toujours ouvert dans Jira et supprime automatiquement le tag si le ticket est fermé.

## Risques Résiduels
- La fonction Lambda a besoin d'un rôle IAM avec les permissions de modifier les buckets S3. Si un attaquant compromet la fonction Lambda, il pourrait utiliser ce rôle pour perturber l'environnement.
- La remédiation automatisée peut parfois casser des applications légitimes si la base de référence est trop stricte. C'est pourquoi le processus d'exception est critique.
