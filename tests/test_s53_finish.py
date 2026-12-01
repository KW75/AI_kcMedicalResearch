"""Session 53 cont. 32: OCR Finance second prompt; appraisal Known Issue 70 close-out."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "SOURCE_CODE" / "pipelines" / "appraisal"))

import grade_calc as g  # noqa: E402

FINANCE = ROOT / "SOURCE_CODE" / "pipelines" / "ocr" / "finance.py"
GUIDE = ROOT / "docs" / "appraisal" / "appraisal-guide.md"
FIX = ROOT / "tests" / "fixtures" / "appraisal_ang_20261201_062734.md"
ANOTHER = "Another currency and new rate, or press Enter to continue: "


def _fin():
    return FINANCE.read_text(encoding="utf-8")


def test_finance_second_prompt_is_short():
    src = _fin()
    assert f'ANOTHER_PROMPT = "{ANOTHER}"' in src
    assert "input_fn(prompt)" in src
    a = src.index("changes[code] = rate")
    assert "prompt = ANOTHER_PROMPT" in src[a:a + 200]


def test_finance_not_understood_shows_full_prompt_again():
    src = _fin()
    i = src.index("Not understood:")
    assert "prompt = RATE_PROMPT" in src[i:i + 250]


def _after_eqs(out):
    lines = out.splitlines()
    i = next(n for n, ln in enumerate(lines)
             if re.match(r"^#+\s*Evidence Quality Statement", ln))
    return lines[i + 1]


def test_eqs_gets_app_note_on_mismatch():
    out, r = g.apply_grade_check(FIX.read_text(encoding="utf-8"))
    assert r.mismatch
    assert _after_eqs(out).startswith(
        "Note from the app: the GRADE level is Very Low, not Moderate")


def test_no_eqs_note_when_model_level_matches():
    t = FIX.read_text(encoding="utf-8").replace(
        "* **Quality of evidence:** Moderate.", "* **Quality of evidence:** Very Low.")
    out, r = g.apply_grade_check(t)
    assert r.calculated and not r.mismatch
    assert "Note from the app" not in out


def test_guide_surrogate_outcome_is_downgrade_1():
    assert ('a surrogate outcome alone is "downgrade 1" (serious)'
            in GUIDE.read_text(encoding="utf-8"))
