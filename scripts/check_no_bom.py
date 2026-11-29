#!/usr/bin/env python3
"""
Fail if any source file git would commit starts with a UTF-8 BOM.

Checks the files `git ls-files --cached --others --exclude-standard` lists
(tracked files plus new files that are not git-ignored), so test data in
git-ignored folders such as reference/, input/, output/ and reports/ never
blocks a PR (Session 53). Without git (no .git folder, or git missing) it
falls back to every file under the root. IGNORE_DIRS applies in both cases.
See Known Issue #60.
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

# Dotfiles have no suffix to Python (Path(".gitattributes").suffix == ""),
# so CHECK_SUFFIXES can never match them. Check these by exact name.
# .env is left out on purpose: it holds API keys and is never tracked.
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


def scan(root: Path) -> list[Path]:
    offenders: list[Path] = []
    for path in files_to_check(root):
        try:
            with path.open("rb") as fh:
                head = fh.read(3)
        except OSError:
            continue
        if head == BOM:
            offenders.append(path)
    return offenders


def main() -> int:
    offenders = scan(REPO_ROOT)
    if not offenders:
        print(f"[check_no_bom] OK - no UTF-8 BOMs found under {REPO_ROOT} "
              f"({scan_mode(REPO_ROOT)})")
        return 0
    print(f"[check_no_bom] FAIL - {len(offenders)} file(s) start with a UTF-8 BOM:")
    for path in offenders:
        print(f"  {path.relative_to(REPO_ROOT)}")
    print()
    print("Fix with: python scripts/strip_bom.py")
    return 1


if __name__ == "__main__":
    sys.exit(main())
