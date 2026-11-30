"""Session 53 (cont. 10): default exchange rates.

launcher 10 Setup -> 5 Set default exchange rate writes
docs/OCR/default_exchange_rates.txt (git-ignored). OCR Finance reads it as
defaults; a rate typed at the Finance prompt is used for that run only and is
never saved. A missing file is copied once from the old
reference/ocr_finance/Reference_exchange_rates.txt.
"""
import importlib
import importlib.util
import sys
import types
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

import pytest

ROOT = Path(__file__).resolve().parents[1]
SRC = str(ROOT / "SOURCE_CODE")
if SRC not in sys.path:
    sys.path.insert(0, SRC)
TODAY = "2026-11-29"
SEED = "local,HKD\nUSD,7.80,2026-11-01\nGBP,10.22\n"
MAJORS_FOR_HKD = 9


def _er():
    return importlib.import_module("exchange_rates")


def _text(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


@pytest.fixture
def launcher(monkeypatch):
    monkeypatch.setitem(sys.modules, "colorama",
                        types.SimpleNamespace(init=lambda *a, **k: None))
    spec = importlib.util.spec_from_file_location(
        "launcher_s53_rates", ROOT / "scripts" / "launcher.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _menu(launcher, monkeypatch, tmp_path, answers, seed=SEED):
    rates = tmp_path / "docs" / "OCR" / "default_exchange_rates.txt"
    rates.parent.mkdir(parents=True)
    rates.write_bytes(seed.encode("utf-8"))
    monkeypatch.setattr(launcher, "RATES_FILE", rates)
    monkeypatch.setattr(launcher, "RATES_SEEDS", [])
    monkeypatch.setattr(launcher.exchange_rates, "today", lambda: TODAY)
    with patch.object(launcher, "clear"), \
         patch.object(launcher, "safe_input", side_effect=list(answers)) as ask:
        launcher.exchange_rates_menu()
    return rates, ask


def _lines(p):
    return p.read_text(encoding="utf-8").splitlines()


def test_rates_file_lives_in_docs_ocr():
    assert _er().REL.as_posix() == "docs/OCR/default_exchange_rates.txt"


def test_missing_file_copied_once_from_old_reference_file(tmp_path):
    old = tmp_path / "reference" / "ocr_finance" / "Reference_exchange_rates.txt"
    old.parent.mkdir(parents=True)
    old.write_bytes("\ufeffLocal Currency: HKD\n* 1 USD \u2248 7.84 HKD\n".encode("utf-8"))
    new = tmp_path / "docs" / "OCR" / "default_exchange_rates.txt"
    book = _er().load(new, log=lambda *a: None, seeds=[tmp_path / "none.csv", old])
    assert book["local"] == "HKD" and book["rates"]["USD"] == Decimal("7.84")
    assert new.is_file() and not new.read_bytes().startswith(b"\xef\xbb\xbf")
    assert old.is_file()


def test_missing_file_without_seed_gets_template(tmp_path):
    new = tmp_path / "docs" / "OCR" / "default_exchange_rates.txt"
    book = _er().load(new, log=lambda *a: None)
    assert "local,HKD" in new.read_text(encoding="utf-8")
    assert book["rates"] == {"HKD": Decimal("1")}


def test_save_and_load_round_trip(tmp_path):
    er = _er()
    p = tmp_path / "r.txt"
    book = {"local": "HKD", "rates": {"HKD": Decimal("1")}, "dates": {}}
    er.set_rate(book, "USD", Decimal("7.85"), TODAY)
    er.set_rate(book, "JPY", Decimal("0.052"), TODAY)
    er.save(p, book)
    lines = _lines(p)
    assert "local,HKD" in lines and "USD,7.85,2026-11-29" in lines
    again = er.load(p, log=lambda *a: None)
    assert again["rates"] == {"HKD": Decimal("1"), "USD": Decimal("7.85"),
                              "JPY": Decimal("0.052")}


def test_parse_answer():
    er = _er()
    assert er.parse_answer("") == "keep" and er.parse_answer("  ") == "keep"
    assert er.parse_answer("-") == "remove"
    assert er.parse_answer("7.8") == Decimal("7.8")
    assert er.parse_answer("1,234.5") == Decimal("1234.5")
    for bad in ("abc", "0", "-3", "nan", "inf"):
        assert er.parse_answer(bad) is None, bad


def test_set_local_clears_rates():
    er = _er()
    book = {"local": "HKD", "rates": {"HKD": Decimal("1"), "USD": Decimal("7.8")},
            "dates": {"USD": TODAY}}
    er.set_local(book, "EUR")
    assert book == {"local": "EUR", "rates": {"EUR": Decimal("1")}, "dates": {}}


def test_listed_codes_majors_without_local_then_others():
    er = _er()
    book = {"local": "HKD", "rates": {"HKD": Decimal("1"), "NZD": Decimal("4.6")},
            "dates": {}}
    codes = er.listed_codes(book)
    assert codes[:3] == ["USD", "EUR", "GBP"] and "HKD" not in codes
    assert len(codes) == MAJORS_FOR_HKD + 1 and codes[-1] == "NZD"


def test_setup_menu_offers_item_5(launcher):
    with patch.object(launcher, "clear"), patch.object(launcher, "banner"), \
         patch.object(launcher, "exchange_rates_menu") as menu, \
         patch.object(launcher, "safe_input", side_effect=["5", "0"]) as ask:
        launcher.setup_menu()
    menu.assert_called_once()
    assert any("[0-6]" in str(c.args[0]) for c in ask.call_args_list)  # item 6 added (Session 53 cont. 18)
    assert ("5", "Set default exchange rate") in [i[:2] for i in launcher.SETUP_ITEMS]


def test_setup_changes_major_rates_one_by_one(launcher, monkeypatch, tmp_path):
    answers = ["1", "7.85", "8.5"] + [""] * (MAJORS_FOR_HKD - 2) + ["0"]
    rates, _ = _menu(launcher, monkeypatch, tmp_path, answers)
    lines = _lines(rates)
    assert "USD,7.85,2026-11-29" in lines and "EUR,8.5,2026-11-29" in lines
    assert "GBP,10.22" in lines and "local,HKD" in lines


def test_setup_bad_rate_asks_again(launcher, monkeypatch, tmp_path):
    answers = ["1", "abc", "7.9"] + [""] * (MAJORS_FOR_HKD - 1) + ["0"]
    rates, ask = _menu(launcher, monkeypatch, tmp_path, answers)
    assert "USD,7.9,2026-11-29" in _lines(rates)
    assert sum("1 USD = ?" in str(c.args[0]) for c in ask.call_args_list) == 2


def test_setup_dash_removes_a_rate(launcher, monkeypatch, tmp_path):
    answers = ["1", "-"] + [""] * (MAJORS_FOR_HKD - 1) + ["0"]
    rates, _ = _menu(launcher, monkeypatch, tmp_path, answers)
    lines = _lines(rates)
    assert not any(l.startswith("USD") for l in lines) and "GBP,10.22" in lines


def test_setup_adds_another_currency(launcher, monkeypatch, tmp_path):
    rates, _ = _menu(launcher, monkeypatch, tmp_path, ["2", "nzd", "4.6", "0"])
    assert "NZD,4.6,2026-11-29" in _lines(rates)


def test_setup_change_local_asks_and_clears(launcher, monkeypatch, tmp_path):
    rates, _ = _menu(launcher, monkeypatch, tmp_path, ["3", "EUR", "y", "0"])
    lines = _lines(rates)
    assert "local,EUR" in lines
    assert not any(l.startswith(("USD", "GBP")) for l in lines)


def test_setup_change_local_no_keeps_everything(launcher, monkeypatch, tmp_path):
    rates, _ = _menu(launcher, monkeypatch, tmp_path, ["3", "EUR", "n", "0"])
    assert rates.read_bytes() == SEED.encode("utf-8")


def test_finance_prompt_rate_is_for_this_run_only():
    fin = importlib.import_module("pipelines.ocr.finance")
    assert fin.RATES_REL == _er().REL
    assert not hasattr(fin, "save_rates")
    note = fin.RUN_ONLY_NOTE
    assert "this run only" in note and "not saved" in note
    assert "10 Setup -> 5 Set default exchange rate" in note


def test_gitignore_keeps_docs_ocr_out_of_git():
    assert "docs/OCR/" in [l.strip() for l in _text(".gitignore").splitlines()]


def test_dockerignore_keeps_docs_ocr_out_of_images():
    lines = [l.strip() for l in _text(".dockerignore").splitlines()]
    assert "docs/OCR/" in lines and lines.index("docs/OCR/") > lines.index("!docs/")


def test_bom_scripts_skip_the_rates_folder():
    for rel in ("scripts/check_no_bom.py", "scripts/strip_bom.py"):
        assert '"OCR",' in _text(rel), rel


def test_ocr_readme_describes_default_rates():
    text = " ".join(_text("Readme/readme_ocr_pipeline.txt").split())
    for phrase in ("docs/OCR/default_exchange_rates.txt",
                   "10 Setup -> 5 Set default exchange rate",
                   "for this run only", "never saved"):
        assert phrase in text, phrase


def test_setup_docs_name_item_5():
    for rel in ("README.md", "Readme/Setup_Instructions_for_Users.txt"):
        text = " ".join(_text(rel).split())
        assert "10 Setup -> 5 Set default exchange rate" in text, rel
