[🇬🇧 Read in English](cloud-baseline_en.md) | 🇫🇷 Version Française

# Politique de Base de Sécurité Cloud

## 1. Objectif
Ce document définit les configurations de sécurité obligatoires pour toutes les ressources AWS. C'est la "source de vérité" pour les règles AWS Config et le système CSPM. Tout écart est considéré comme un incident de sécurité.

## 2. Contrôles Obligatoires

### Stockage (S3)
- **Chiffrement :** Tous les buckets doivent avoir le chiffrement par défaut activé (AES-256 ou AWS KMS).
- **Accès Public :** Le blocage de l'accès public doit être activé au niveau du compte et du bucket. Aucun bucket ne peut être public à moins d'avoir un tag d'exception approuvé.
- **Journalisation :** La journalisation des accès au serveur doit être activée pour tous les buckets contenant des données sensibles.

### Gestion des Identités et des Accès (IAM)
- **MFA :** Le MFA doit être imposé pour le compte root et tous les utilisateurs humains.
- **Clés d'Accès :** Aucune clé d'accès à longue durée de vie pour les utilisateurs humains. Utiliser IAM Identity Center (SSO).
- **Politique de Mot de Passe :** Minimum 14 caractères, exigeant des symboles et des chiffres.

### Réseau (VPC)
- **Flow Logs :** Les VPC Flow Logs doivent être activés pour tous les VPC afin de capturer le trafic réseau.
- **Groupes de Sécurité :** Aucun groupe de sécurité ne peut autoriser l'entrée depuis `0.0.0.0/0` sur le port 22 (SSH) ou le port 3389 (RDP).

### Journalisation et Surveillance
- **CloudTrail :** Doit être activé dans toutes les régions.
- **GuardDuty :** Doit être activé dans tous les comptes.

## 3. Application
Les violations de cette base seront automatiquement corrigées par le bot Lambda CSPM. Les violations répétées seront escaladées au CISO et pourraient entraîner la suspension temporaire de l'accès à la console AWS de l'ingénieur.
