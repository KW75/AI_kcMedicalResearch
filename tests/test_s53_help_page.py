"""Session 53: Readme/flashcard-help.html matches the app.

Before: the page said v2.4.6, 401 tests, ~53% coverage, 6 modes and
qwen-vl-max, and had no OCR, Data Analysis, SaMD or Setup card.
These tests read the facts from the code, so the page cannot drift
again without a test failing.
"""
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HELP = ROOT / "Readme" / "flashcard-help.html"
MAIN = ROOT / "SOURCE_CODE" / "main.py"
LAUNCHER = ROOT / "scripts" / "launcher.py"


def _read(p):
    with open(p, encoding="utf-8", newline="") as f:
        return f.read()


def _page():
    return _read(HELP)


def _card(card_id):
    page = _page()
    start = page.find(f'id="card-{card_id}"')
    assert start != -1, f"no card-{card_id}"
    end = page.find('id="card-', start + 1)
    return page[start:] if end == -1 else page[start:end]


def _code_file(name, marker):
    for p in sorted((ROOT / "SOURCE_CODE").rglob(name)):
        text = _read(p)
        if marker in text:
            return text
    raise AssertionError(f"{name} with {marker} not found")


def test_version_matches_main_py():
    m = re.search(r'^VERSION\s*=\s*"([^"]+)"', _read(MAIN), re.M)
    assert m
    page = _page()
    assert f"v{m.group(1)}" in page
    assert "@@" not in page


def test_no_stale_claims():
    page = _page()
    assert 'id="card-start"' in page
    for stale in ["v2.4.6", "401 tests", "53% coverage", "6 modes",
                  "qwen-vl-max", "DEFAULT_PROVIDER=deepseek"]:
        assert stale not in page, stale


def test_every_mode_has_a_card():
    m = re.search(r'add_argument\("--mode".*?choices=\[(.*?)\]', _read(MAIN), re.S)
    assert m
    modes = re.findall(r'"(\w+)"', m.group(1))
    assert len(modes) >= 9
    for mode in modes:
        assert f"--mode {mode}" in _card(mode), mode


def test_cards_carry_the_launcher_menu_numbers():
    pairs = re.findall(r"\(\s*'(\d+)',\s*'[^']*',\s*'--mode (\w+)'", _read(LAUNCHER))
    assert len(pairs) >= 3
    page = _page()
    for num, mode in pairs:
        assert f'id="card-{mode}" data-menu="{num}"' in page, (num, mode)
    assert 'id="card-setup" data-menu="10"' in page


def test_setup_items_match_the_launcher():
    labels = re.findall(r'<span class="setup-item">([^<]+)</span>', _card("setup"))
    assert len(labels) >= 5
    launcher = _read(LAUNCHER).lower()
    for label in labels:
        assert label.lower() in launcher, label


def test_setup_card_explains_default_exchange_rate():
    card = _card("setup")
    assert "Set default exchange rate" in card
    assert "docs/OCR/default_exchange_rates.txt" in card


def test_ocr_card_says_prompt_rate_is_not_saved():
    card = _card("ocr")
    assert "this run only" in card.lower()
    assert "not saved" in card.lower()
    assert "docs/OCR/default_exchange_rates.txt" in card


def test_provider_default_models_match_code():
    card = _card("providers")
    text = _code_file("providers.py", "CODE_DEFAULT_PROVIDER")
    defaults = re.findall(r'os\.getenv\("(\w+_MODEL)",\s*"([^"]+)"\)', text)
    assert defaults
    for name, value in defaults:
        assert value in card, (name, value)
    m = re.search(r'CODE_DEFAULT_PROVIDER\s*=\s*"(\w+)"', text)
    assert m and f"{m.group(1)} (default)" in card.lower()
    m = re.search(r'OLLAMA_DEFAULT_MODEL\s*=\s*"([^"]+)"',
                  _code_file("ollama_models.py", "OLLAMA_DEFAULT_MODEL"))
    assert m and m.group(1) in card


def test_every_main_py_flag_is_listed():
    flags = set(re.findall(r'add_argument\(\s*[\'"](--[\w-]+)', _read(MAIN)))
    assert len(flags) >= 15
    card = _card("flags")
    for flag in sorted(flags):
        assert f"<code>{flag}" in card, flag


def test_start_card_covers_windows_and_mac():
    card = _card("start")
    assert "scripts\\windows\\AI_kcMedicalResearch_CLI.bat" in card
    assert "bash scripts/macos/Mac_kcMedicalResearch_CLI.sh" in card
    assert "cd ~/AI_kcMedicalResearch" in card
    assert (ROOT / "scripts" / "windows" / "AI_kcMedicalResearch_CLI.bat").is_file()
    assert (ROOT / "scripts" / "macos" / "Mac_kcMedicalResearch_CLI.sh").is_file()


def test_data_analysis_card_says_no_ai():
    card = _card("data_analysis")
    assert "no ai" in card.lower()
    assert "input/data_analysis/" in card
    assert ".csv" in card and ".xlsx" in card


def test_samd_card_states_decision_support_only():
    card = _card("samd").lower()
    assert "decision support" in card
    assert "not a certified medical device" in card


def test_page_is_self_contained_and_links_resolve():
    page = _page()
    assert page.isascii()
    assert 'id="card-providers"' in page and 'id="card-flags"' in page
    assert "function toggle(" in page and "function toggleAll(" in page
    assert not re.search(r'<(script|link|img)[^>]+(src|href)="https?:', page)
    for href in re.findall(r'href="([^"#][^"]*)"', page):
        if href.startswith("http"):
            continue
        target = (HELP.parent / href).resolve()
        assert target.is_file(), href
        assert target.name in os.listdir(target.parent), href
