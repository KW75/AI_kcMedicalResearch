"""Session 53 (cont. 8): reference/ is local test data, never committed.

Checked with .gitignore alone, in a fresh git repo with no global or system
git config, so a local .git/info/exclude cannot hide a gap (before this,
reference/SaMD/ was kept out of git only by one PC's .git/info/exclude).
Pinned:
- any file or folder put in reference/ is ignored: SaMD test reports, the
  OCR Finance rates file, new folders, loose files;
- only the SR worked-example files in reference/sr_cbt_fibromyalgia/ stay
  committable (tests and docs read them);
- .gitignore has one reference/ block; architecture.md says so.
"""
import os
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SAMPLES = ("reference/sr_cbt_fibromyalgia/prisma_criteria.yaml",
           "reference/sr_cbt_fibromyalgia/pico_sample.json",
           "reference/sr_cbt_fibromyalgia/study_overrides.yaml")
pytestmark = pytest.mark.skipif(shutil.which("git") is None, reason="git not installed")


def _env(tmp_path):
    env = dict(os.environ)
    g = tmp_path / "empty_gitconfig"
    g.write_text("", encoding="utf-8")
    env["GIT_CONFIG_GLOBAL"] = str(g)
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    env["XDG_CONFIG_HOME"] = str(tmp_path / "xdg")
    return env


def _ignored(tmp_path, rels):
    """{rel: True if ignored} using only the project's .gitignore."""
    repo = tmp_path / "repo"
    repo.mkdir()
    env = _env(tmp_path)
    subprocess.run(["git", "init", "-q", str(repo)], check=True, env=env,
                   capture_output=True)
    shutil.copy2(ROOT / ".gitignore", repo / ".gitignore")
    out = {}
    for rel in rels:
        p = repo / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("x", encoding="utf-8")
    for rel in rels:
        r = subprocess.run(["git", "check-ignore", "--no-index", "-q", rel], cwd=repo,
                           env=env, capture_output=True)
        assert r.returncode in (0, 1), r.stderr
        out[rel] = r.returncode == 0
    return out


def test_samd_test_reports_and_rates_file_are_ignored(tmp_path):
    got = _ignored(tmp_path, ["reference/SaMD/Blood test 2024, CBC.pdf",
                              "reference/SaMD/lab photo.jpg",
                              "reference/ocr_finance/Reference_exchange_rates.txt"])
    assert got == {k: True for k in got}


def test_a_new_folder_is_ignored_and_sr_samples_stay_committable(tmp_path):
    got = _ignored(tmp_path, ["reference/new_test_set/data.csv",
                              "reference/sr_cbt_fibromyalgia/trial1.pdf",
                              "reference/sr_cbt_fibromyalgia/paper_text/trial1.txt",
                              *SAMPLES])
    assert got["reference/new_test_set/data.csv"]
    assert got["reference/sr_cbt_fibromyalgia/trial1.pdf"]
    assert got["reference/sr_cbt_fibromyalgia/paper_text/trial1.txt"]
    for s in SAMPLES:
        assert not got[s], s


def test_a_loose_file_in_reference_is_ignored(tmp_path):
    assert _ignored(tmp_path, ["reference/notes.txt"]) == {"reference/notes.txt": True}


def test_gitignore_has_one_reference_block():
    lines = [l.strip() for l in (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()]
    assert "reference/*" in lines
    assert "reference/ocr_finance/" not in lines
    assert lines.count("!reference/sr_cbt_fibromyalgia/") == 1
    for s in SAMPLES:
        assert lines.count("!" + s) == 1, s


def test_architecture_says_reference_is_git_ignored():
    text = (ROOT / "docs" / "project" / "architecture.md").read_text(encoding="utf-8")
    line = next(l for l in text.splitlines() if "+-- reference/" in l)
    assert "git-ignored" in line and "standard" in line
