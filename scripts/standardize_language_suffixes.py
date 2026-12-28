from pathlib import Path
import re

ROOT = Path.cwd()
EXCLUDED = {".git", ".venv", "venv", "node_modules", ".terraform", "__pycache__"}
REPLACEMENTS = (
    (re.compile(r"_EN_FR\.md", re.I), ".en-fr.md"),
    (re.compile(r"_en-fr\.md", re.I), ".en-fr.md"),
    (re.compile(r"_en\.md", re.I), ".en.md"),
    (re.compile(r"_fr\.md", re.I), ".fr.md"),
)
TEXT_SUFFIXES = {".md", ".py", ".yml", ".yaml", ".toml", ".json", ".sh", ".ps1", ".txt", ".xml", ".html", ".js", ".ts", ".tf", ".hcl", ".csv"}

def update_quality_validator(text):
    text = text.replace('r"_(?:EN_FR|en-fr)\\.md$"', 'r"\\.en-fr\\.md$"')
    text = text.replace('r"_en\\.md$"', 'r"\\.en\\.md$"')
    text = text.replace('r"_fr\\.md$"', 'r"\\.fr\\.md$"')
    text = text.replace('r"_en\\.md$", "_fr.md"', 'r"\\.en\\.md$", ".fr.md"')
    text = text.replace('r"_fr\\.md$", ""', 'r"\\.fr\\.md$", ""')
    text = text.replace('s+"_en.md", s+".md"', 's+".en.md", s+".md"')
    text = text.replace('re.sub(r"_en\\.md$", "_fr.md", p, flags=re.I)', 're.sub(r"\\.en\\.md$", ".fr.md", p, flags=re.I)')
    text = text.replace('re.sub(r"_fr\\.md$", "_en.md", p, flags=re.I)', 're.sub(r"\\.fr\\.md$", ".en.md", p, flags=re.I)')
    return text

changed = []
for path in ROOT.rglob("*"):
    if not path.is_file() or path.name in {"standardize_language_suffixes.py", "quality.yml"} or EXCLUDED.intersection(path.parts) or path.suffix.lower() not in TEXT_SUFFIXES:
        continue
    try:
        original = path.read_text(encoding="utf-8-sig")
    except (UnicodeDecodeError, OSError):
        continue
    updated = original
    for pattern, replacement in REPLACEMENTS:
        updated = pattern.sub(replacement, updated)
    if path.name == "quality.yml":
        updated = update_quality_validator(updated)
    if path.name == "quality.yml":
        repo = ROOT.name
        special = {
            "lab1-nis2-dora-risk-management": '"04-operations/incident-reporting-evidence.en.md":"04-operations/preuves-declaration-incidents.fr.md"',
            "lab13-data-privacy-governance": '"04-operations/processor-breach-escalation.en.md":"04-operations/processor-breach-escalation.fr.md"',
            "lab18-crisis-management": '"04-operations/third-party-crisis-escalation.en.md":"04-operations/third-party-crisis-escalation.fr.md"',
        }
        if repo in special:
            updated = re.sub(r'"[^"]+\.en\.md":"[^"]+\.fr\.md"', special[repo], updated)
    if updated != original:
        path.write_text(updated, encoding="utf-8", newline="\n")
        changed.append(path.relative_to(ROOT).as_posix())

remaining = []
for path in ROOT.rglob("*.md"):
    if not EXCLUDED.intersection(path.parts) and re.search(r"_(?:en|fr|en_fr|en-fr)\.md$", path.name, re.I):
        remaining.append(path.relative_to(ROOT).as_posix())
if remaining:
    raise SystemExit("Legacy language suffixes remain: " + ", ".join(remaining))
print(f"Updated {len(changed)} files.")
for item in changed:
    print(item)
