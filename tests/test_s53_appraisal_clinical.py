"""Session 53 (cont. 25): Appraisal clinical content in docs/appraisal/
(sent to the AI with every article): one tool per study design, item counts
of the classic checklists, RoB 2 unreported concealment = Some concerns, no
fixed percentage cut-offs, GRADE steps that add up, accuracy rules.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs" / "appraisal"


def _read(name):
    with open(DOCS / name, encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


def _crit():
    return _read("scoring-criteria.md")


def _guide():
    return _read("appraisal-guide.md")


def _section(text, start):
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        if ln.startswith(start):
            out = []
            for nxt in lines[i + 1:]:
                if nxt.startswith("## "):
                    break
                out.append(nxt)
            return out
    raise AssertionError("section not found: " + start)


def _numbered(lines):
    return [ln for ln in lines if re.match(r"\d+\. ", ln)]


def test_each_design_has_a_tool():
    c = _crit()
    for tool in ("RoB 2", "CASP Cohort Study Checklist",
                 "CASP Case Control Study Checklist",
                 "JBI Checklist for Analytical Cross Sectional Studies",
                 "AMSTAR 2"):
        assert tool in c, tool


def test_casp_cohort_has_12_questions():
    assert len(_numbered(_section(_crit(), "## Cohort Studies"))) == 12


def test_casp_case_control_has_11_questions():
    assert len(_numbered(_section(_crit(), "## Case-Control Studies"))) == 11


def test_jbi_cross_sectional_has_8_items():
    s = _section(_crit(), "## Analytical Cross-Sectional Studies")
    assert len(_numbered(s)) == 8


def test_amstar2_has_16_items_7_critical():
    items = _numbered(_section(_crit(), "## Systematic Reviews"))
    assert len(items) == 16
    assert sum(1 for ln in items if ln.rstrip().endswith("(C)")) == 7


def test_rob2_unreported_concealment_is_some_concerns():
    row = [ln for ln in _crit().split("\n")
           if ln.startswith("| Randomisation process |")]
    assert len(row) == 1
    cells = row[0].split("|")
    assert "Concealment not reported" in cells[3]


def test_no_fixed_percentage_cutoffs():
    for text in (_crit(), _guide()):
        assert re.search(r"\d+\s*%", text) is None


def test_grade_steps_must_add_up():
    assert "final level must equal the start minus the downgrades" in _crit()
    assert "Show the GRADE steps" in _guide()


def test_grade_single_study_and_surrogate():
    c = _crit()
    assert "single study" in c
    assert "surrogate outcome" in c


def test_sources_and_casp_licence():
    c = _crit()
    assert "CC BY-NC-SA" in c
    assert "BMJ 2017;358:j4008" in c
    assert "BMJ 2019;366:l4898" in c


def test_guide_names_the_tool_per_design():
    g = _guide()
    for tool in ("CASP case-control", "JBI", "AMSTAR 2", "RoB 2"):
        assert tool in g, tool


def test_guide_accuracy_rules():
    g = _guide()
    assert "with the outcome and time point" in g
    assert 'write "not reported" instead' in g
