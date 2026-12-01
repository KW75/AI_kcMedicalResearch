"""Item 23 / Known Issue #70: the app calculates the GRADE final level.

Run 20261201_062734 wrote High - 1 - 1 - 1 = Moderate; it should be Very Low.
Rules: RCT = High, observational = Low, anything else not calculated;
downgrades only; one fixed line per domain; floor Very Low; no defaults.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "SOURCE_CODE" / "pipelines" / "appraisal"))

import grade_calc as g  # noqa: E402

ANG = [
    "Risk of bias: downgrade 1 - some concerns",
    "Inconsistency: no downgrade - single study",
    "Indirectness: downgrade 1 - NFR threshold is a surrogate outcome",
    "Imprecision: downgrade 1 - n = 32",
    "Publication bias: no downgrade - not assessed",
    "GRADE steps: High - 1 (risk of bias) - 1 (indirectness) - 1 (imprecision) = Moderate",
    "Quality of evidence: Moderate",
]

NONE_DOWN = [f"{d}: no downgrade - fine" for d in g.DOMAINS]


def _grade(lines, design_line="Study design: RCT", heading="## 7. GRADE",
           tail=("", "## 8. Conclusion", "Text.")):
    body = [heading]
    if design_line:
        body.append(design_line)
    return "\n".join(body + list(lines) + list(tail)) + "\n"


def test_ang_shape_gives_very_low_and_flags_model_moderate():
    r = g.calculate_grade(_grade(ANG))
    assert r.calculated and r.start == "High" and r.level == "Very Low"
    assert r.model_level == "Moderate" and r.mismatch
    assert r.steps() == ("High - 1 (risk of bias) - 1 (indirectness) "
                         "- 1 (imprecision) = Very Low")
    assert "Model wrote Moderate; the steps give Very Low" in r.message()


def test_run_062734_bare_downgrade_is_not_calculated():
    lines = [
        "Risk of bias: Downgrade (Some concerns)",
        "Inconsistency: No downgrade (Not judged from a single study)",
        "Indirectness: Downgrade (surrogate outcome)",
        "Imprecision: Downgrade (Small sample size, n=32 total)",
        "Publication bias: No downgrade (Not assessed/reported)",
        "Quality of evidence: Moderate.",
    ]
    r = g.calculate_grade(_grade(lines))
    assert not r.calculated and r.level is None
    msg = r.message()
    assert msg.startswith("GRADE not calculated:")
    for d in ("Risk of bias", "Indirectness", "Imprecision"):
        assert d in msg
    assert "Inconsistency" not in msg


def test_floor_is_very_low():
    lines = ["Risk of bias: downgrade 2 - x", "Inconsistency: downgrade 2 - x",
             "Indirectness: downgrade 1 - x", "Imprecision: downgrade 1 - x",
             "Publication bias: downgrade 1 - x"]
    r = g.calculate_grade(_grade(lines))
    assert r.calculated and r.level == "Very Low"


def test_observational_starts_low():
    r0 = g.calculate_grade(_grade(NONE_DOWN, "Study design: observational (cohort)"))
    assert r0.start == "Low" and r0.level == "Low"
    one = ["Risk of bias: downgrade 1 - x"] + NONE_DOWN[1:]
    r1 = g.calculate_grade(_grade(one, "Study design: case-control"))
    assert r1.level == "Very Low"


def test_rct_no_downgrades_matching_model_has_no_flag():
    r = g.calculate_grade(_grade(NONE_DOWN + ["Quality of evidence: High"]))
    assert r.level == "High" and not r.mismatch
    assert "Model wrote" not in r.message()


def test_missing_domain_is_unreadable():
    r = g.calculate_grade(_grade(NONE_DOWN[:4]))
    assert not r.calculated and "Publication bias unreadable" in r.message()


def test_duplicate_domain_is_unreadable():
    r = g.calculate_grade(_grade(NONE_DOWN + ["Imprecision: downgrade 1 - x"]))
    assert not r.calculated and "Imprecision" in r.message()


def test_copied_instruction_line_is_unreadable():
    lines = ["Risk of bias: no downgrade | downgrade 1 | downgrade 2 - <reason>"] + NONE_DOWN[1:]
    r = g.calculate_grade(_grade(lines))
    assert not r.calculated and "Risk of bias" in r.message()


def test_upgrade_is_not_calculated():
    r = g.calculate_grade(_grade(NONE_DOWN + ["Large effect: upgrade 1"]))
    assert not r.calculated and "upgrade" in r.message()


def test_review_and_non_randomised_designs_not_calculated():
    for d in ("Study design: systematic review of RCTs",
              "Study design: non-randomised controlled trial"):
        r = g.calculate_grade(_grade(NONE_DOWN, d))
        assert not r.calculated and "design" in r.message()


def test_missing_design_line_and_design_argument():
    text = _grade(NONE_DOWN, design_line=None)
    assert "study design line missing" in g.calculate_grade(text).message()
    assert g.calculate_grade(text, design="RCT").level == "High"


def test_no_grade_section():
    r = g.calculate_grade("## 1. Summary\nText.\n")
    assert not r.calculated and "GRADE section not found" in r.message()


def test_risk_of_bias_line_outside_grade_section_is_ignored():
    text = "## 5. Risk of bias\nRisk of bias: downgrade 2 - x\n\n" + _grade(NONE_DOWN)
    assert g.calculate_grade(text).level == "High"


def test_bold_labels_and_bold_heading_parse():
    lines = ["**Risk of bias:** downgrade 1 - x", "- **Inconsistency**: no downgrade - x",
             "1. Indirectness: no downgrade - x", "Imprecision: Downgrade 1 - x",
             "Publication bias: no downgrade - x"]
    r = g.calculate_grade(_grade(lines, heading="**7. GRADE**",
                                 tail=("", "**8. Conclusion**", "Text.")))
    assert r.calculated and r.level == "Low"


def test_apply_puts_app_level_first_and_keeps_model_line():
    new, r = g.apply_grade_check(_grade(ANG))
    lines = new.splitlines()
    i = lines.index("## 7. GRADE")
    assert lines[i + 1].startswith("GRADE level calculated by the app: Very Low")
    assert "Model wrote Moderate; the steps give Very Low" in lines[i + 1]
    assert "Quality of evidence: Moderate" in new  # never fixed silently


def test_apply_not_calculated_marks_model_text_unchecked():
    new, _ = g.apply_grade_check(_grade(NONE_DOWN[:4]))
    i = new.splitlines().index("## 7. GRADE")
    line = new.splitlines()[i + 1]
    assert line.startswith("GRADE not calculated:") and "unchecked" in line


def test_apply_without_section_appends_message():
    new, _ = g.apply_grade_check("## 1. Summary\nText.\n")
    assert new.rstrip().endswith("No GRADE level was checked.")
