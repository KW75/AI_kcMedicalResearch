"""Session 53 (cont. 20): the Setup guide explains the Desktop icons.

Readme/Setup_Instructions_for_Users.txt has a section "Make icons on your
Desktop" after Step 3: how to reach 10 Setup -> 6, the five icon names, and
what to do after moving the folder or when Windows shows old pictures.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUIDE = ROOT / "Readme" / "Setup_Instructions_for_Users.txt"
HEADING = "Make icons on your Desktop"
NAMES = ["AI_kcMedicalResearch Help", "AI_kcMedicalResearch input",
         "AI_kcMedicalResearch reports", "AI_kcMedicalResearch output"]


def _text():
    return GUIDE.read_text(encoding="utf-8")


def _section():
    text = _text()
    i = text.find(HEADING)
    assert i != -1, "no Desktop icons section"
    m = re.compile(r"\n-{20,}").search(text, i)
    return text[i:m.start() if m else len(text)]


def test_guide_lists_the_steps_and_the_five_icons():
    s = _section()
    assert "10 Setup -> 6" in s
    assert "6 Create desktop shortcuts" in s
    assert "AI_kcMedicalResearch " in s and "starts the app" in s
    for name in NAMES:
        assert name in s, name
    assert "Tip - icons on your Desktop" not in _text()


def test_guide_says_start_the_app_once_first():
    s = _section()
    assert "started once" in s
    assert "scripts folder" in s


def test_guide_explains_moving_and_old_pictures():
    s = _section().lower()
    assert "move" in s
    assert "nothing else on your desktop" in s
    assert "restart" in s
