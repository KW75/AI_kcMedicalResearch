"""Known Issue #70 / Next work item 23: grade_calc on the REAL run 062734 report.

The fixture is the unedited .md from output/appraisal/ (run 20261201_062734,
gemma4:e4b). Facts in it (checked Session 53 cont. 30):
- no heading contains GRADE; the domains are bullets under
  '## 7. Overall Judgement' ('* **GRADE Domains Check:**');
- downgraded domains say plain 'Downgrade (...)', with no 1 or 2;
- the size of each downgrade is only in '* **GRADE Steps:** High - 1 (risk of
  bias) - 1 (indirectness) - 1 (imprecision) = Moderate.';
- the study design is only in section 1.
Decision B (Dr. Chan, 2026-12-01): a plain 'Downgrade' takes its size from the
report's own GRADE Steps line. No size anywhere, or the two disagree ->
unreadable. No defaults.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "SOURCE_CODE" / "pipelines" / "appraisal"))

import grade_calc as g  # noqa: E402

FIXTURE = ROOT / "tests" / "fixtures" / "appraisal_ang_20261201_062734.md"
RCT = "* **Study design:** Randomized Controlled Trial (RCT)"
REAL_DOMAINS = [
    "Risk of bias: Downgrade (Some concerns)",
    "Inconsistency: No downgrade (Not judged from a single study)",
    "Indirectness: Downgrade (NFR threshold is a surrogate outcome)",
    "Imprecision: Downgrade (Small sample size, n=32 total)",
    "Publication bias: No downgrade (Not assessed/reported)",
]
STEPS_3 = "High - 1 (risk of bias) - 1 (indirectness) - 1 (imprecision) = Moderate."


def _real():
    return FIXTURE.read_text(encoding="utf-8")


def _report(domains, steps=None, design=RCT):
    """Same layout as the real report: design in section 1, GRADE as bullets."""
    body = ["# Critical Appraisal Report", "", "## 1. Study Details"]
    if design:
        body.append(design)
    body += ["", "## 7. Overall Judgement", "* **GRADE Domains Check:**"]
    body += [f"    * {d}" for d in domains]
    if steps:
        body.append(f"* **GRADE Steps:** {steps}")
    body.append("* **Quality of evidence:** Moderate.")
    return "\n".join(body) + "\n"


# ---------- the real report ----------
def test_fixture_is_the_unedited_run_output():
    t = _real()
    assert f"* **GRADE Steps:** {STEPS_3}" in t
    assert re.search(r"^\s*\* Risk of bias: Downgrade \(Some concerns\)\s*$", t, re.M)
    assert not re.search(r"^#+ .*GRADE", t, re.M)  # no GRADE heading


def test_real_report_gives_very_low():
    r = g.calculate_grade(_real())
    assert r.calculated, r.reason
    assert r.start == "High"
    assert r.downgrades == {"Risk of bias": 1, "Inconsistency": 0, "Indirectness": 1,
                            "Imprecision": 1, "Publication bias": 0}
    assert r.level == "Very Low"


def test_real_report_flags_model_moderate():
    r = g.calculate_grade(_real())
    assert r.model_level == "Moderate" and r.mismatch
    assert "Model wrote Moderate; the steps give Very Low" in r.message()


def test_apply_puts_app_line_under_overall_judgement_and_keeps_model_text():
    out, _ = g.apply_grade_check(_real())
    lines = out.splitlines()
    i = next(n for n, ln in enumerate(lines) if ln.startswith("## 7. Overall Judgement"))
    assert lines[i + 1].startswith("GRADE level calculated by the app: Very Low")
    assert "* **Quality of evidence:** Moderate." in out


# ---------- decision B rules, real layout ----------
def test_plain_downgrade_without_steps_line_is_unreadable():
    r = g.calculate_grade(_report(REAL_DOMAINS))
    assert not r.calculated and r.level is None
    for d in ("Risk of bias", "Indirectness", "Imprecision"):
        assert d in r.reason


def test_plain_downgrade_missing_from_steps_line_is_unreadable():
    r = g.calculate_grade(_report(REAL_DOMAINS,
                                  steps="High - 1 (risk of bias) - 1 (indirectness) = Low."))
    assert not r.calculated
    assert "Imprecision" in r.reason and "Risk of bias" not in r.reason


def test_steps_line_size_two_is_used():
    r = g.calculate_grade(_report(REAL_DOMAINS, steps=(
        "High - 2 (risk of bias) - 1 (indirectness) - 1 (imprecision) = Very Low.")))
    assert r.calculated, r.reason
    assert r.downgrades["Risk of bias"] == 2 and r.level == "Very Low"


def test_steps_line_contradicting_no_downgrade_is_unreadable():
    r = g.calculate_grade(_report(REAL_DOMAINS, steps=(
        "High - 1 (risk of bias) - 1 (inconsistency) - 1 (indirectness) "
        "- 1 (imprecision) = Very Low.")))
    assert not r.calculated and "Inconsistency" in r.reason


# ---------- design read from section 1 ----------
def test_design_from_section_1_cohort_starts_low():
    none_down = [f"{d}: No downgrade (fine)" for d in g.DOMAINS]
    r = g.calculate_grade(_report(none_down, design="* **Study design:** Prospective cohort study"))
    assert r.calculated, r.reason
    assert r.start == "Low" and r.level == "Low"


def test_no_design_anywhere_is_not_calculated():
    r = g.calculate_grade(_report(REAL_DOMAINS, steps=STEPS_3, design=None))
    assert not r.calculated and "study design" in r.reason
