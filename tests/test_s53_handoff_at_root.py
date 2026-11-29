"""Session 53 (cont. 9): HANDOFF.md (the developer log) lives at the repo
root; Readme/ holds only material for users (pipeline readmes, setup notes,
the help page)."""
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ME = Path(__file__).resolve()
SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", ".pytest_cache", "input",
             "output", "reports", "reference", "htmlcov", "debug"}
TEXT = {".py", ".md", ".txt", ".yml", ".yaml", ".html", ".bat", ".sh",
        ".toml", ".ini", ".cfg", ".json"}
DOTFILES = {".gitignore", ".gitattributes", ".dockerignore", ".env.example"}


def _text_files():
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if Path(name).suffix.lower() in TEXT or name in DOTFILES:
                yield Path(dirpath) / name


def test_handoff_is_at_the_repo_root():
    assert (ROOT / "HANDOFF.md").is_file()
    assert not (ROOT / "Readme" / "HANDOFF.md").exists()


def test_no_file_points_to_readme_handoff():
    rx = re.compile(r"Readme[/\\]HANDOFF")
    bad = []
    for p in _text_files():
        if p.name == "HANDOFF.md" or p.resolve() == ME:
            continue
        if rx.search(p.read_text(encoding="utf-8", errors="replace")):
            bad.append(p.relative_to(ROOT).as_posix())
    assert not bad, f"these files still name Readme/HANDOFF: {bad}"


def test_architecture_tree_shows_handoff_at_root():
    lines = (ROOT / "docs" / "project" / "architecture.md").read_text(
        encoding="utf-8").splitlines()
    readme = [line for line in lines if "+-- Readme/" in line]
    assert readme and all("HANDOFF" not in line for line in readme)
    assert any("+-- HANDOFF.md" in line for line in lines)
