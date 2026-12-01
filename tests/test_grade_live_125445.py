"""Live run 20261201_125445 (gemma4:e4b, new guide): item 23 e passed (cont. 32)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "SOURCE_CODE" / "pipelines" / "appraisal"))

import grade_calc as g  # noqa: E402

FIXTURE = ROOT / "tests" / "fixtures" / "appraisal_ang_20261201_125445.md"
APP = ("GRADE level calculated by the app: Very Low (High - 1 (risk of bias) "
       "- 2 (indirectness) - 1 (imprecision) = Very Low). "
       "Model wrote Moderate; the steps give Very Low.")


def _text():
    return FIXTURE.read_text(encoding="utf-8")


def test_live_report_carries_app_line_once():
    t = _text()
    assert t.count("GRADE level calculated by the app:") == 1
    assert APP in t


def test_model_text_recalculates_to_the_same_result():
    model_only = "\n".join(ln for ln in _text().splitlines()
                           if not ln.startswith("GRADE level calculated by the app:"))
    r = g.calculate_grade(model_only)
    assert r.calculated, r.reason
    assert r.downgrades == {"Risk of bias": 1, "Inconsistency": 0, "Indirectness": 2,
                            "Imprecision": 1, "Publication bias": 0}
    assert r.level == "Very Low" and r.model_level == "Moderate" and r.mismatch
