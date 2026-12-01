"""Session 53 PR F: appraisal honesty rules, GRADE order, LaTeX safety net,
clearing old results (Setup guide and help page)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "SOURCE_CODE") not in sys.path:
    sys.path.insert(0, str(ROOT / "SOURCE_CODE"))

from pipelines.appraisal import appraisal as ap  # noqa: E402

GUIDE = "docs/appraisal/appraisal-guide.md"
CRIT = "docs/appraisal/scoring-criteria.md"
README_AP = "Readme/readme_appraisal_pipeline.txt"
SETUP = "Readme/Setup_Instructions_for_Users.txt"
HELP = "Readme/flashcard-help.html"


def _read(rel):
    with open(ROOT / rel, encoding="utf-8", newline="") as f:
        return f.read()


def test_guide_missing_data_reasons_only_if_given():
    assert 'otherwise write "not reported by group"' in _read(GUIDE)


def test_guide_never_infers_risk_of_bias_reasons():
    g = _read(GUIDE)
    assert "never infer it from the design" in g
    assert "intention-to-treat" in g


def test_guide_grade_domains_come_before_the_steps():
    g = _read(GUIDE)
    s7 = g[g.index("### 7. Overall Judgement"):]
    a = s7.index("Check all five GRADE domains")
    b = s7.index("Show the GRADE steps")
    c = s7.index("Quality of evidence")
    assert a < b < c


def test_guide_final_level_matches_downgrades():
    g = _read(GUIDE)
    assert "The final level must match the number of downgrades" in g
    # Known Issue #70: the size of each downgrade, as in scoring-criteria.md
    assert '"no downgrade", "downgrade 1" (serious) or "downgrade 2" (very serious)' in g


def test_guide_judges_on_clinical_outcomes_not_surrogates():
    assert "not on a surrogate outcome alone" in _read(GUIDE)


def test_scoring_criteria_missing_data_rule():
    assert 'otherwise write "not reported by group"' in _read(CRIT)


def test_latex_symbols_become_plain_text_but_dollars_stay():
    raw = ("Some concerns $\\rightarrow$ Downgrade; n $\\geq$ 3; "
           "4.4 $\\pm$ 13.7 mA; less than $10,000 and $5,000")
    assert ap._strip_fences(raw) == ("Some concerns -> Downgrade; n >= 3; "
                                     "4.4 +/- 13.7 mA; less than $10,000 and $5,000")


def test_readme_warns_local_model_can_invent_details():
    assert "can invent details the paper does not report" in _read(README_AP)


def test_readme_says_the_app_adds_the_ai_statement():
    t = _read(README_AP)
    assert "The app adds a statement" in t
    assert "The guidelines ask the AI to end every report" not in t


def test_setup_guide_explains_clearing_old_results():
    t = _read(SETUP)
    assert " CLEARING OLD RESULTS" in t
    assert "The app never deletes anything." in t
    assert "study_overrides.yaml" in t
    assert t.isascii()


def test_help_page_points_to_clearing_old_results():
    t = _read(HELP)
    assert "CLEARING OLD RESULTS" in t
    assert "invent details the article does not report" in t
