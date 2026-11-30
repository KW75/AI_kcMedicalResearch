"""Session 53 (cont. 16): README.md is for developers.

The user download (GitHub Download ZIP, like git archive) leaves README.md
out; users start from Readme/Setup_Instructions_for_Users.txt. README.md
says so near the top (GitHub still shows it on the repo page), files that
ship to users no longer send them to README, and the Setup guide explains
the app folder and asks users not to change the app's files.
"""
import io
import re
import subprocess
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SETUP = "Readme/Setup_Instructions_for_Users.txt"
BAT = "scripts/windows/AI_kcMedicalResearch_CLI.bat"
SH = "scripts/macos/Mac_kcMedicalResearch_CLI.sh"
OLD_POINTERS = re.compile(r"see README|and README\.md|README Step|README setup")


def _read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def _flat(rel):
    return " ".join(_read(rel).split())


def _download():
    data = subprocess.run(
        ["git", "archive", "--worktree-attributes", "--format=tar", "HEAD"],
        cwd=str(ROOT), capture_output=True, check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        return {m.name for m in tar.getmembers() if m.isfile()}


def test_download_leaves_out_readme_md():
    names = _download()
    assert "README.md" not in names
    assert SETUP in names


def test_readme_top_sends_users_to_the_setup_guide():
    top = "\n".join(_read("README.md").splitlines()[:10])
    assert "This README.md is for developers" in top
    assert SETUP in top


def test_files_users_get_do_not_send_them_to_readme():
    shipped = [BAT, SH, "requirements.txt"]
    shipped += sorted(p.relative_to(ROOT).as_posix()
                      for p in (ROOT / "Readme").iterdir() if p.is_file())
    hits = []
    for rel in shipped:
        for n, line in enumerate(_read(rel).splitlines(), 1):
            if OLD_POINTERS.search(line):
                hits.append(f"{rel}:{n}: {line.strip()}")
    assert not hits, hits


def test_launchers_point_to_the_setup_guide():
    for rel in (BAT, SH):
        assert "Setup_Instructions_for_Users.txt, Step 5" in _read(rel), rel


def test_setup_guide_says_readme_is_for_developers():
    text = _flat(SETUP)
    assert "the README.md you see on the GitHub page is for developers" in text


def test_setup_guide_explains_the_app_folder():
    text = _flat(SETUP)
    assert "WHAT IS IN THE APP FOLDER" in text
    for word in ("input", "output", "reports", "Readme", ".env", "docs/OCR",
                 "SOURCE_CODE"):
        assert word in text, word


def test_setup_guide_asks_users_not_to_change_the_app():
    text = _flat(SETUP)
    for phrase in ("DO NOT CHANGE THE APP'S FILES", "SOURCE_CODE/prompts",
                   "download the app again"):
        assert phrase in text, phrase
