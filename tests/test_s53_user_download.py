"""Session 53 (cont. 14): what users download, and the Setup guide.

GitHub "Download ZIP" (like git archive) leaves out paths marked
export-ignore in .gitattributes. Before: users got tests/, reference/,
HANDOFF.md and other developer files (393 files). Now only the app.
Also: the Setup guide named old models (qwen2.5, llama3.2), and README
ended with Session 29 developer notes already kept in HANDOFF.md.
"""
import io
import re
import subprocess
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEV_DIRS = ("tests/", "reference/", "docs/project/", ".github/")
DEV_FILES = {"HANDOFF.md", "README.md", "scripts/check_no_bom.py",
             "scripts/strip_bom.py",
             "scripts/sr_score_run.py", "pytest.ini", ".dockerignore"}
NEEDED = ["SOURCE_CODE/main.py", "SOURCE_CODE/prompts/builder-prompt.md",
          "scripts/launcher.py",
          "scripts/windows/AI_kcMedicalResearch_CLI.bat",
          "scripts/macos/Mac_kcMedicalResearch_CLI.sh", "requirements.txt",
          ".env.example", "Readme/flashcard-help.html",
          "Readme/Setup_Instructions_for_Users.txt", "docs/sr/REVIEWER_GUIDE.md"]
SETUP = "Readme/Setup_Instructions_for_Users.txt"


def _git(*args):
    return subprocess.run(["git", *args], cwd=str(ROOT), capture_output=True,
                          check=True).stdout


def _download():
    data = _git("archive", "--worktree-attributes", "--format=tar", "HEAD")
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        return {m.name for m in tar.getmembers() if m.isfile()}


def _is_dev(path):
    return path.startswith(DEV_DIRS) or path in DEV_FILES


def _read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def _flat(rel):
    return " ".join(_read(rel).split())


def test_download_leaves_out_developer_files():
    left_in = sorted(n for n in _download() if _is_dev(n))
    assert not left_in, left_in[:10]


def test_download_is_the_app_and_nothing_is_missing():
    tracked = {n for n in _git("ls-files", "-z").decode("utf-8").split("\0") if n}
    names = _download()
    assert names == {n for n in tracked if not _is_dev(n)
                     and n not in (".gitignore", ".gitattributes")}
    for rel in NEEDED:
        assert rel in names, rel


def test_export_ignore_rules_are_anchored_and_spare_the_app():
    rules = [l.split()[0] for l in _read(".gitattributes").splitlines()
             if l.strip().endswith("export-ignore")]
    assert len(rules) >= 6
    for rule in rules:
        assert rule.startswith("/"), rule
        for keep in ("/SOURCE_CODE", "/scripts/launcher.py", "/scripts/windows",
                     "/scripts/macos", "/Readme", "/requirements.txt", "/.env.example"):
            assert not rule.startswith(keep), rule


def test_setup_guide_uses_the_current_local_model():
    m = re.search(r"^OLLAMA_MODEL=(\S+)", _read(".env.example"), re.M)
    assert m
    text = _read(SETUP)
    assert "ollama pull " + m.group(1) in text
    for old in ("qwen2.5", "llama3.2"):
        assert old not in text, old


def test_setup_guide_uses_the_setup_menu():
    text = _flat(SETUP)
    for phrase in ("10 Setup -> 1 API keys", "10 Setup -> 2 Local AI",
                   "rename the copy to just .env"):
        assert phrase in text, phrase


def test_setup_guide_explains_the_vision_model():
    text = _flat(SETUP)
    assert "ollama pull qwen3-vl:30b-a3b-instruct" in text
    assert "9 SaMD" in text


def test_readme_has_no_developer_session_notes():
    assert "## Session 29" not in _read("README.md")


def test_handoff_keeps_the_lines_only_the_readme_had():
    text = _read("HANDOFF.md")
    for line in ("(call_ai_with_fallback chain = [ollama])",
                 "FIXED (Session 40, v2.11): rob2_tool.py reads `OLLAMA_HOST` too",
                 "FIXED (Session 40, v2.11): SR extraction runs on Ollama"):
        assert line in text, line


def test_sr_readme_says_the_scorer_needs_the_full_copy():
    assert "not with the Download ZIP" in _flat("Readme/readme_sr_pipeline.txt")
