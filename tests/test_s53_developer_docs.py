"""Session 53 (cont. 17): docs/project/ is developer documentation.

architecture.md, PRD.md and decision-log.md are written for developers and
kept up to date: the tree, the user download rules, developer tooling, the
modes numbered as the launcher menu, and this session's decisions.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs" / "project"
NEW_DECISIONS = [
    "## 2026-11-28: SaMD pipeline frozen; new work goes to Data Analysis",
    "## 2026-11-28: Data Analysis computes in Python and calls no AI",
    "## 2026-11-29: One requirements file and one CI job",
    "## 2026-11-29: reference/ is git-ignored",
    "## 2026-11-29: HANDOFF.md at the repo root",
    "## 2026-11-29: Default exchange rates kept on the machine",
    "## 2026-11-29: check_no_bom checks only files git would commit",
    "## 2026-11-30: User download without developer files; README.md for developers",
    "## 2026-11-30: Role prompts stay in the app, in SOURCE_CODE/prompts/",
    "## 2026-11-30: docs/project/ is developer documentation",
]


def _read(name):
    return (DOCS / name).read_text(encoding="utf-8")


def _flat(name):
    return " ".join(_read(name).split())


def test_docs_say_they_are_for_developers():
    for name in ("architecture.md", "PRD.md", "decision-log.md"):
        assert "Developer document" in _read(name), name


def test_architecture_test_count_pointer_needs_no_line_number():
    lines = _read("architecture.md").splitlines()
    line = next(l for l in lines if "+-- tests/" in l)
    assert "README line" not in line
    assert "Tests line" in line
    top = (ROOT / "README.md").read_text(encoding="utf-8").splitlines()[:15]
    assert any(l.strip().startswith("Tests:") for l in top)


def test_architecture_tree_shows_current_files():
    lines = _read("architecture.md").splitlines()

    def one(tag):
        hits = [l for l in lines if tag in l]
        assert len(hits) == 1, (tag, hits)
        return hits[0]

    assert "git-ignored" in one("+-- OCR/")
    assert "export-ignore" in one("+-- .gitattributes")
    assert "one requirements file" in one("+-- requirements.txt")
    assert "Setup guide" in one("+-- README.md")
    assert "Setup_Instructions_for_Users.txt" in one("+-- Readme/")


def test_architecture_lists_every_export_ignore_rule():
    text = _flat("architecture.md")
    assert "## User download" in text
    rules = [l.split()[0] for l in
             (ROOT / ".gitattributes").read_text(encoding="utf-8").splitlines()
             if l.strip().endswith("export-ignore")]
    assert rules
    missing = [r for r in rules if r not in text]
    assert not missing, missing


def test_architecture_describes_developer_tooling():
    text = _flat("architecture.md")
    for phrase in ("## Developer tooling", "files git would commit",
                   "one CI job",
                   "requirements.txt is the one requirements file"):
        assert phrase in text, phrase


def test_architecture_records_the_dead_coding_doc_entries():
    text = _flat("architecture.md")
    assert "DOC_FILES_BY_ROLE" in text
    src = (ROOT / "SOURCE_CODE" / "main.py").read_text(encoding="utf-8")
    for name in ("PRD.md", "architecture.md", "decision-log.md"):
        if f'DOCS_CODING / "{name}"' in src:
            assert not (ROOT / "docs" / "coding" / name).exists(), name
            assert f"docs/coding/{name}" in text, name


def test_prd_numbers_modes_as_the_launcher_menu():
    text = _read("PRD.md")
    modes = [(1, "Coding"), (2, "Writing"), (3, "Appraisal"), (4, "Search"),
             (5, "RCT Search"), (6, "Systematic Review"), (7, "Data Analysis"),
             (8, "OCR"), (9, "SaMD"), (10, "Setup")]
    for n, name in modes:
        assert re.search(rf"^### {n}\. {re.escape(name)}", text, re.M), name
    assert "being built" not in text


def test_prd_describes_distribution():
    text = _flat("PRD.md")
    for phrase in ("## Distribution", "Download ZIP",
                   "Readme/Setup_Instructions_for_Users.txt", "git clone",
                   "SOURCE_CODE/prompts"):
        assert phrase in text, phrase


def test_decision_log_has_this_sessions_decisions():
    text = _read("decision-log.md")
    for h in NEW_DECISIONS:
        assert h in text, h
    old = text.index("## 2026-11-20: SaMD mode replaces launcher menu 9")
    assert all(text.index(h) > old for h in NEW_DECISIONS)
