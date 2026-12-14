# Security Policy

## Supported Versions
This laboratory is a reference implementation. Security fixes are applied to the `main` branch.

## Reporting a Vulnerability
Do not open a public issue for security vulnerabilities. Open a private security advisory on this repository or contact dy@gbahou.com.

## Security Controls in This Lab
- Secrets are never committed. `.gitignore` and secret scanning are enforced in CI.
- Dependencies are pinned and scanned with `pip-audit`, Trivy and OSV-Scanner.
- Terraform, Docker and application code are scanned in the quality pipeline.
- Default credentials are not used. Credentials are read from environment variables or a secrets manager.

<details>
<summary>Version francaise</summary>

# Politique de securite

## Versions supportees
Ce laboratoire est une implementation de reference. Les correctifs de securite sont appliques sur la branche `main`.

## Signalement d une vulnerabilite
Ne pas ouvrir d issue publique pour une vulnerabilite de securite. Ouvrir une advisory privee sur ce depot ou contacter dy@gbahou.com.

## Controles de securite dans ce laboratoire
- Aucun secret n est commite. `.gitignore` et le scan de secrets sont appliques en CI.
- Les dependances sont epinglees et scannees avec `pip-audit`, Trivy et OSV-Scanner.
- Terraform, Docker et le code applicatif sont scannes dans le pipeline qualite.
- Aucun identifiant par defaut. Les identifiants proviennent de variables d environnement ou d un gestionnaire de secrets.

</details>
