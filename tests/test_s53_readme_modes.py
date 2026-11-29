"""Session 53 (cont. 13): README.md matches the app.

Before: README listed 6 of the 9 modes (no Data Analysis, OCR or SaMD) and
told users to "Use the UI launchers (..._UI.bat / Mac_..._UI.sh) for the web
interface" - those files were removed with the Streamlit UI (Session 33).
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def _modes_section():
    text = _read("README.md")
    start = text.index("## Modes")
    end = text.index("\n## ", start + 1)
    return text[start:end]


def test_modes_table_lists_every_mode():
    m = re.search(r'add_argument\("--mode".*?choices=\[(.*?)\]',
                  _read("SOURCE_CODE/main.py"), re.S)
    assert m
    modes = re.findall(r'"(\w+)"', m.group(1))
    assert len(modes) >= 9
    section = _modes_section()
    for mode in modes:
        assert f"`--mode {mode}`" in section, mode


def test_modes_table_carries_launcher_menu_numbers():
    pairs = re.findall(r"\(\s*'(\d+)',\s*'[^']*',\s*'--mode (\w+)'",
                       _read("scripts/launcher.py"))
    assert len(pairs) >= 3
    section = _modes_section()
    for num, mode in pairs:
        assert re.search(rf"^\| *{num} *\|[^\n]*`--mode {mode}`", section, re.M), (num, mode)


def test_readme_has_no_ui_launcher_line():
    text = _read("README.md")
    assert "_UI.bat" not in text
    assert "_UI.sh" not in text


def test_data_analysis_row_says_no_ai():
    rows = [l for l in _modes_section().splitlines() if "`--mode data_analysis`" in l]
    assert len(rows) == 1
    assert "No AI" in rows[0]


def test_intro_names_the_newer_modes():
    intro = _read("README.md").split("\n## ", 1)[0].lower()
    for word in ("data analysis", "ocr", "samd"):
        assert word in intro, word
