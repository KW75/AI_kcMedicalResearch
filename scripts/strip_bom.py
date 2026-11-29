#!/usr/bin/env python3
"""
Strip UTF-8 BOMs from the source files check_no_bom.py checks.

Uses the same file list and ignore rules as check_no_bom.py: files git would
commit (tracked plus new, not git-ignored), or every file when git is not
available. Git-ignored files such as test data in reference/ are never
changed (Session 53). See Known Issue #60.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

IGNORE_DIRS = {
    "ocr_finance",  # Session 50: local exchange-rate file; Notepad may add a BOM
    "OCR",  # Session 53: docs/OCR default exchange rates; Notepad may add a BOM
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    "node_modules",
    "output",
    "reports",
    "input",
    ".idea",
    ".vscode",
    "htmlcov",
    "dist",
    "build",
    ".egg-info",
}

CHECK_SUFFIXES = {
    ".py", ".pyi",
    ".md", ".txt", ".rst",
    ".yml", ".yaml",
    ".toml", ".ini", ".cfg",
    ".json",
    ".sh", ".bat", ".ps1", ".cmd",
    ".html", ".css", ".js",
}

# Must match check_no_bom.py exactly; tests/test_strip_bom.py checks this.
# Dotfiles have no suffix to Python (Path(".gitattributes").suffix == ""),
# so they are matched by exact name. .env is left out: it holds API keys.
CHECK_NAMES = {
    ".gitattributes",
    ".gitignore",
    ".env.example",
    ".editorconfig",
}

BOM = b"\xef\xbb\xbf"

# Session 53: tracked files plus new files that are not git-ignored.
GIT_LS_FILES = ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"]


def is_ignored(path: Path) -> bool:
    return any(part in IGNORE_DIRS for part in path.parts)


def git_files(root: Path) -> list[Path] | None:
    """Files git would commit under root (tracked plus new files that are
    not git-ignored), or None when git cannot tell (no .git, git missing)."""
    if not (root / ".git").exists():
        return None
    try:
        proc = subprocess.run(GIT_LS_FILES, cwd=str(root), capture_output=True)
    except OSError:
        return None
    if proc.returncode != 0:
        return None
    names = proc.stdout.decode("utf-8", errors="replace").split("\0")
    return [root / name for name in names if name]


def files_to_check(root: Path) -> list[Path]:
    """Source files to check: git's list when available, else every file.
    Must match in check_no_bom.py and strip_bom.py (tests check this)."""
    listed = git_files(root)
    candidates = sorted(listed) if listed is not None else root.rglob("*")
    out: list[Path] = []
    for path in candidates:
        if not path.is_file():
            continue
        if is_ignored(path.relative_to(root)):
            continue
        if path.suffix.lower() not in CHECK_SUFFIXES and path.name not in CHECK_NAMES:
            continue
        out.append(path)
    return out


def scan_mode(root: Path) -> str:
    """One line for the output: which files were checked."""
    if git_files(root) is None:
        return "all files; git not available"
    return "files git would commit; git-ignored files skipped"


def strip(root: Path) -> list[Path]:
    stripped: list[Path] = []
    for path in files_to_check(root):
        try:
            with path.open("rb") as fh:
                data = fh.read()
        except OSError:
            continue
        if data.startswith(BOM):
            with path.open("wb") as fh:
                fh.write(data[len(BOM):])
            stripped.append(path)
    return stripped


def main() -> int:
    stripped = strip(REPO_ROOT)
    if not stripped:
        print("No BOMs found; nothing to do.")
        return 0
    print(f"Stripped BOM from {len(stripped)} file(s):")
    for path in stripped:
        print(f"  {path.relative_to(REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
