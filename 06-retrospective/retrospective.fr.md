[Read in English](retrospective_en.md) | Version Française

# Retour d'Expérience : Lab 16

## Ce qui a bien fonctionné
- **Services AWS natifs :** AWS Config et EventBridge illustrent une conception possible de surveillance de posture à l’aide de services natifs. Le laboratoire ne démontre pas une rentabilité comparative ; celle-ci nécessite une comparaison des coûts, de la couverture et du modèle opérationnel avec les solutions alternatives.
- **Remédiation automatisée :** Le code Lambda illustre une voie possible de remédiation dans un environnement contrôlé. Aucune modification de bucket en production ni aucun gain de temps n'est revendiqué sans preuve d'exécution datée ; la remédiation doit préserver les preuves, respecter les exceptions approuvées et échouer de manière sûre.

## Ce que je ferais différemment
- **Déploiement Terraform :** Au lieu d'un événement simulé, je déploierais la fonction Lambda en utilisant Terraform pour rendre le lab entièrement reproductible.
- **Gestion des Exceptions :** Le processus d'exception repose sur des tags. J'ajouterais un script qui vérifie si le ticket d'exception est toujours ouvert dans Jira et supprime automatiquement le tag si le ticket est fermé.

## Risques Résiduels
- La fonction Lambda a besoin d'un rôle IAM avec les permissions de modifier les buckets S3. Si un attaquant compromet la fonction Lambda, il pourrait utiliser ce rôle pour perturber l'environnement.
- La remédiation automatisée peut parfois casser des applications légitimes si la base de référence est trop stricte. C'est pourquoi le processus d'exception est critique.

## Note sur les preuves et l'interprétation

L'architecture et les scripts constituent des éléments de conception ou de sandbox, sauf preuve contraire dans un compte rendu d'exécution daté. Ne pas qualifier la capacité d'auto-réparatrice ni affirmer qu'un bucket a été corrigé automatiquement sans preuve issue du workflow déployé. La remédiation doit respecter les exceptions de services publics approuvées, préserver les preuves et échouer de manière sûre.
