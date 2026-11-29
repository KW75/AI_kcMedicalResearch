"""Session 53: one requirements file (requirements.txt) for colleagues and CI.

Pinned:
- requirements.txt is the only requirements file in the project.
- Every package line is an exact pin (==), so every install matches.
- No file names the removed requirements files (Readme/HANDOFF.md keeps the
  history).
- CI has one job; it installs requirements.txt like the launchers, checks the
  installed packages agree, runs the suite and the coverage report.
- Packages no code imports are not listed (docx2txt, pypdf, pywin32,
  pdf2image, biopython, tqdm); pytesseract and the test tools are.
"""
import os
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
REQ = ROOT / "requirements.txt"
SKIP = {".git", ".venv", ".venv.old", "venv", "env", "__pycache__", ".pytest_cache",
        "node_modules", ".mypy_cache", ".ruff_cache", "site-packages"}
SKIP_ROOT = {"input", "output", "reports"}
TEXT = {".py", ".md", ".txt", ".yml", ".yaml", ".toml", ".cfg", ".ini", ".html",
        ".bat", ".sh", ".command", ".ps1", ".json"}
OLD = re.compile(r"requirements-(base|ci|local|ocr)\.txt|pipelines/sr/requirements\.txt")
NOT_USED = ("docx2txt", "pypdf", "pywin32", "pdf2image", "biopython", "tqdm")
PIN = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*==[0-9][0-9A-Za-z.]*")


def _walk():
    for root, dirs, files in os.walk(ROOT):
        r = Path(root)
        top = r == ROOT
        dirs[:] = [d for d in dirs if d not in SKIP and not (top and d in SKIP_ROOT)]
        for name in files:
            yield r / name


def _lines():
    out = []
    for raw in REQ.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if line:
            out.append(line)
    return out


def _names():
    return {re.split(r"[<>=!~;\[ ]", line, maxsplit=1)[0].lower() for line in _lines()}


def test_requirements_txt_is_the_only_requirements_file():
    found = sorted(p.relative_to(ROOT).as_posix() for p in _walk()
                   if p.name.lower().startswith("requirements") and p.suffix == ".txt")
    assert found == ["requirements.txt"]


def test_every_package_is_pinned_exactly():
    assert [line for line in _lines() if not PIN.fullmatch(line)] == []


def test_no_file_names_a_removed_requirements_file():
    me = Path(__file__).resolve()
    hits = []
    for p in _walk():
        if p.suffix.lower() not in TEXT or p.name == "HANDOFF.md" or p.resolve() == me:
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        hits += [f"{p.relative_to(ROOT).as_posix()}:{i}"
                 for i, line in enumerate(text.splitlines(), 1) if OLD.search(line)]
    assert hits == []


def test_ci_has_one_job_installing_requirements_txt():
    ci = ROOT / ".github" / "workflows" / "ci.yml"
    jobs = yaml.safe_load(ci.read_text(encoding="utf-8"))["jobs"]
    assert list(jobs) == ["test"]
    runs = "\n".join(step.get("run", "") for step in jobs["test"]["steps"])
    assert "python -m pip install -r requirements.txt" in runs
    assert "python -m pip check" in runs
    assert 'pytest -m "not live"' in runs and "--cov=SOURCE_CODE" in runs


def test_packages_no_code_imports_are_not_listed():
    assert sorted(set(NOT_USED) & _names()) == []


def test_pytesseract_and_test_tools_are_pinned():
    names = _names()
    for pkg in ("pytesseract", "pytest", "pytest-cov", "httpx", "openpyxl",
                "scikit-learn", "python-docx"):
        assert pkg in names, pkg


def test_install_hint_names_requirements_txt():
    from pipelines.data_analysis import forest
    assert forest.INSTALL_HINT == "python -m pip install -r requirements.txt"
