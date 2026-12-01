"""OCR Finance: the rate wording tells users what to type (Session 53 cont. 31)."""
import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FINANCE = ROOT / "SOURCE_CODE" / "pipelines" / "ocr" / "finance.py"
README = ROOT / "Readme" / "readme_ocr_pipeline.txt"
PROMPT = ('To override default rate for this run only; key in currency and new rate '
          '(e.g. USD 7.79) after the ":" at end of line and press enter. '
          'Enter with empty line will use the default rate: ')


def test_rate_prompt_has_the_new_wording():
    src = FINANCE.read_text(encoding="utf-8")
    strings = [n.value for n in ast.walk(ast.parse(src))
               if isinstance(n, ast.Constant) and isinstance(n.value, str)]
    assert PROMPT in strings
    assert "Another rate for this run only" not in src


def test_not_understood_message_and_comment_match():
    src = FINANCE.read_text(encoding="utf-8")
    assert "key in a currency listed above" in src
    assert "and its new rate, e.g. USD 7.79" in src
    assert "CODE RATE" not in src


def test_readme_matches_the_prompt():
    text = " ".join(README.read_text(encoding="utf-8").split())
    assert ('key in the currency and new rate (e.g. USD 7.79) after the ":" '
            'at the end of the line and press Enter') in text
    assert "Pressing Enter on an empty line uses the default rate" in text
    assert "CODE RATE" not in text
