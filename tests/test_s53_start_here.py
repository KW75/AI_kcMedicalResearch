"""Session 53 (cont. 21): what users see first in the download.

START_HERE.txt at the top of the folder says how to start and points to the
Setup guide. The user download (GitHub Download ZIP, like git archive) leaves
out .gitignore and .gitattributes. The guide quotes the real
"Create them? [Y/n]" prompt and explains the Windows warning on first start.
"""
import io
import subprocess
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUIDE = "Readme/Setup_Instructions_for_Users.txt"


def _read(rel):
    with open(ROOT / rel, encoding="utf-8", newline="") as f:
        return f.read()


def _archive_names():
    data = subprocess.run(
        ["git", "archive", "--worktree-attributes", "--format=tar", "HEAD"],
        cwd=ROOT, capture_output=True, check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(data)) as t:
        return {m.name for m in t.getmembers() if m.isfile()}


def test_start_here_points_to_the_guide_and_both_starters():
    assert (ROOT / "START_HERE.txt").is_file()
    text = _read("START_HERE.txt")
    assert text.isascii()
    assert all(len(line) <= 62 for line in text.splitlines())
    assert "Readme" in text and "Setup_Instructions_for_Users.txt" in text
    for rel in ("scripts/windows/AI_kcMedicalResearch_CLI.bat",
                "scripts/macos/Mac_kcMedicalResearch_CLI.sh"):
        assert (ROOT / rel).is_file(), rel
    assert "AI_kcMedicalResearch_CLI" in text
    assert "scripts/macos/Mac_kcMedicalResearch_CLI.sh" in text
    assert "10 Setup -> 6" in text


def test_download_has_start_here_but_no_git_files():
    names = _archive_names()
    assert "START_HERE.txt" in names
    assert GUIDE in names
    assert ".gitignore" not in names
    assert ".gitattributes" not in names


def test_guide_quotes_the_real_create_prompt():
    assert "Create them? [Y/n]" in _read("scripts/launcher.py")
    guide = _read(GUIDE)
    assert "Create them? [Y/n]" in guide
    assert "Press Enter to create them" not in guide


def test_windows_warning_is_explained():
    for rel in (GUIDE, "START_HERE.txt"):
        text = _read(rel)
        assert "Windows protected your PC" in text, rel
        assert "More info" in text and "Run anyway" in text, rel


def test_guide_and_architecture_name_the_new_pieces():
    flat = " ".join(_read(GUIDE).split())
    assert "folders are not in the download" in flat
    arch = _read("docs/project/architecture.md")
    assert "+-- START_HERE.txt" in arch
    assert "/.gitignore" in arch and "/.gitattributes" in arch
