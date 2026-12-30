from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def test_root_readme_points_to_the_full_bilingual_overview():
    index = (ROOT / "README.md").read_text(encoding="utf-8")
    overview = (ROOT / "README.md").read_text(encoding="utf-8")

    assert "[English]" in index and "[Français]" in index
    assert "English" in overview
    assert any(term in overview for term in ("Français", "French", "Version française"))


def test_markdown_filenames_use_the_language_suffix_standard():
    legacy = [
        path.relative_to(ROOT).as_posix()
        for path in ROOT.rglob("*.md")
        if re.search(r"_(?:en|fr|en_fr|en-fr)\.md$", path.name, re.I)
    ]
    assert not legacy, f"Legacy language suffixes remain: {legacy}"
