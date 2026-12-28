# Résultats mesurables et registre des preuves

Ce dépôt est un exercice de conception et de formation. Les éléments ci-dessous définissent les preuves nécessaires pour valider les contrôles proposés ; ils ne constituent pas des résultats mesurés en production et ne prétendent pas que les contrôles ont été déployés.

| Mesure | Critère d'acceptation | Preuves requises | Statut actuel |
|---|---|---|---|
| Validation fonctionnelle | Les tests documentés réussissent pour le périmètre défini du lab | Commande, outil/version, sortie datée et SHA du commit | À consigner à chaque exécution |
| Validation de sécurité | Les constats sont examinés et traités selon le périmètre déclaré | Configuration du scanner, constats, dérogations et preuves de remédiation | À consigner à chaque exécution |
| Performance opérationnelle | La charge et la méthode de mesure sont définies avant l'évaluation des objectifs | Observations brutes, source temporelle, environnement et méthode de calcul | Non mesurée |
| Couverture gouvernance/contrôles | Chaque exigence cartographiée dispose d'une justification d'applicabilité et d'un responsable | Référentiel/version, justification, responsable de contrôle et revue | Cartographie de conception uniquement |
| Reprise/gestion des exceptions | Les procédures de reprise et de dérogation sont exercées en sécurité dans un environnement isolé | Compte rendu, approbation, résultat, lacunes et actions correctives | Non testé sauf preuve référencée |

## Registre de reproduction

Pour chaque exercice, consigner le SHA du commit, la date, l'environnement, les versions des outils, les commandes exactes, la configuration, le code de retour, la sortie non modifiée, les écarts et les limites. Stocker les sorties assainies dans `evidence/` et relier chaque élément au test ou à l'exercice correspondant.

## Interprétation et limites

Un contrôle automatisé réussi ne valide que les vérifications effectivement exécutées. Il ne démontre ni conformité réglementaire, ni certification, ni aptitude à la production, ni assurance d'audit, ni efficacité en environnement réel. Ne pas inventer de valeurs de performance ni présenter des objectifs de conception ou scénarios fictifs comme des résultats observés.