[🇬🇧 Read in English](drift-runbook_en.md) | 🇫🇷 Version Française

# Runbook : Réponse à la Dérive de Configuration

## 1. Remédiation Automatisée (Par Défaut)
- **Déclencheur :** Une règle AWS Config détecte un écart (ex: un bucket S3 rendu public).
- **Action :** Le bot de remédiation Lambda rétablit automatiquement la configuration en moins de 5 minutes.
- **Notification :** Un message Slack est envoyé au canal d'ingénierie : *"Le bucket X a été rendu public. Il a été automatiquement rétabli. Veuillez consulter la Politique de Base Cloud."*

## 2. Revue Manuelle (Lorsque l'Automatisation Échoue)
- **Déclencheur :** La fonction Lambda échoue (ex: à cause d'une erreur de permissions), ou la ressource ne peut pas être modifiée automatiquement.
- **Action :** Un ticket P2 (Élevé) est automatiquement créé dans Jira. L'équipe de Sécurité Cloud doit enquêter dans l'heure.
- **Étapes :**
  1. Se connecter à la console AWS avec un accès en lecture seule.
  2. Identifier la ressource et la configuration actuelle.
  3. Appliquer manuellement la configuration sécurisée (en suivant la Base de Sécurité Cloud).
  4. Enquêter sur la raison de l'échec de la correction automatisée et mettre à jour le rôle IAM de la fonction Lambda.

## 3. Processus d'Exception
- **Déclencheur :** Un développeur a *intentionnellement* besoin d'une configuration qui s'écarte de la base (ex: un bucket S3 public pour l'hébergement web statique).
- **Action :** Le développeur doit soumettre une Demande d'Exception.
- **Approbation :** Le CISO doit approuver l'exception.
- **Implémentation :** Le développeur doit ajouter un tag spécifique à la ressource : `Exception-Approved: <Ticket-ID>`. La règle AWS Config est programmée pour ignorer toute ressource portant ce tag.
- **Revue :** Toutes les exceptions sont examinées chaque trimestre. Si la justification métier n'est plus valable, l'exception est révoquée.
