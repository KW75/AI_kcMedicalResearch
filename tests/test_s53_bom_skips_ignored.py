"""Session 53 (cont. 12): check_no_bom.py / strip_bom.py skip git-ignored files.

Before: both scripts walked every file on disk. A test file with a BOM in the
git-ignored reference/ folder stopped PR #138 at check_no_bom, although it
can never be committed. Now they check the files git would commit
(git ls-files --cached --others --exclude-standard) and fall back to every
file only when git cannot tell (no .git folder, git missing).
"""
import importlib.util
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
BOM = b"\xef\xbb\xbf"


def _load(filename, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / filename)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


check = _load("check_no_bom.py", "check_no_bom_s53_ignored")
strip = _load("strip_bom.py", "strip_bom_s53_ignored")


def _git(repo, *args):
    subprocess.run(["git", *args], cwd=str(repo), check=True, capture_output=True)


def _write(p, data):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)


def _rel(paths, root):
    return {Path(p).relative_to(root).as_posix() for p in paths}


@pytest.fixture
def repo(tmp_path):
    """A git repo with reference/ ignored: tracked bad.py with a BOM, a new
    (untracked, not ignored) notes.md with a BOM, and a BOM test-data file
    in the ignored reference/ folder (name with a space)."""
    _git(tmp_path, "init", "-q")
    _write(tmp_path / ".gitignore", b"reference/\n")
    _write(tmp_path / "bad.py", BOM + b"x = 1\n")
    _write(tmp_path / "notes.md", BOM + b"# notes\n")
    _write(tmp_path / "reference" / "data_analysis" / "trial data.txt",
           BOM + b"a,b\n1,2\n")
    _git(tmp_path, "add", "bad.py", ".gitignore")
    return tmp_path


def test_check_skips_git_ignored_files(repo):
    assert _rel(check.scan(repo), repo) == {"bad.py", "notes.md"}


def test_check_lists_tracked_and_new_files_but_not_ignored(repo):
    listed = _rel(check.files_to_check(repo), repo)
    assert {"bad.py", "notes.md", ".gitignore"} <= listed
    assert not any(p.startswith("reference/") for p in listed)


def test_check_without_git_falls_back_to_every_file(tmp_path):
    _write(tmp_path / "reference" / "x.txt", BOM + b"x\n")
    assert check.git_files(tmp_path) is None
    assert _rel(check.files_to_check(tmp_path), tmp_path) == {"reference/x.txt"}
    assert check.scan_mode(tmp_path) == "all files; git not available"


def test_check_main_passes_and_says_ignored_files_are_skipped(repo, monkeypatch, capsys):
    (repo / "bad.py").write_bytes(b"x = 1\n")
    (repo / "notes.md").write_bytes(b"# notes\n")
    monkeypatch.setattr(check, "REPO_ROOT", repo)
    assert check.main() == 0
    out = capsys.readouterr().out
    assert "no UTF-8 BOMs found" in out
    assert "git-ignored files skipped" in out


def test_strip_never_changes_git_ignored_files(repo):
    data = repo / "reference" / "data_analysis" / "trial data.txt"
    before = data.read_bytes()
    assert _rel(strip.strip(repo), repo) == {"bad.py", "notes.md"}
    assert data.read_bytes() == before
    assert (repo / "bad.py").read_bytes() == b"x = 1\n"


def test_strip_uses_the_same_file_list_as_check(repo):
    assert strip.GIT_LS_FILES == check.GIT_LS_FILES
    assert strip.git_files(repo) == check.git_files(repo)
    assert strip.files_to_check(repo) == check.files_to_check(repo)


def test_readme_says_ignored_files_are_not_checked():
    text = " ".join((ROOT / "README.md").read_text(encoding="utf-8").split())
    assert ("git-ignored files (such as test data in `reference/`) are not checked"
            in text)
