"""PR #177: table of counts chosen -> offer the _long.csv copy / remind to rerun."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "SOURCE_CODE"))
from pipelines.data_analysis import cli, counts_switch as cs  # noqa: E402

FILES = ["Ankle.xlsx", "snsData.csv", "UmbrellaHandles.xlsx",
         "UmbrellaHandles_long.csv", "wdbc_with_names.csv"]
PAIRS = [(3, "UmbrellaHandles.xlsx", 4, "UmbrellaHandles_long.csv")]


def _no_input(prompt):
    raise AssertionError(f"unexpected question: {prompt}")


def test_pairs_found():
    assert cs.counts_pairs(FILES) == PAIRS


def test_without_long_copy_no_pair():
    assert cs.counts_pairs(["UmbrellaHandles.xlsx", "snsData.csv"]) == []


def test_enter_switches_to_long(capsys):
    assert cs.offer("UmbrellaHandles.xlsx", PAIRS, lambda p: "", ask=True) == "UmbrellaHandles_long.csv"
    assert "using UmbrellaHandles_long.csv" in capsys.readouterr().out


def test_path_kept_as_path():
    out = cs.offer(Path("D:/x/UmbrellaHandles.xlsx"), PAIRS, lambda p: "", ask=True)
    assert out == Path("D:/x/UmbrellaHandles_long.csv")


def test_no_keeps_file_and_reminds_rerun(capsys):
    assert cs.offer("UmbrellaHandles.xlsx", PAIRS, lambda p: "n", ask=True) == "UmbrellaHandles.xlsx"
    text = capsys.readouterr().out
    assert "run the app again" in text and "choose 4" in text


def test_ask_off_reminder_only(capsys):
    assert cs.offer("UmbrellaHandles.xlsx", PAIRS, _no_input, ask=False) == "UmbrellaHandles.xlsx"
    assert "REMINDER" in capsys.readouterr().out


def test_other_file_no_question():
    assert cs.offer("snsData.csv", PAIRS, _no_input, ask=True) == "snsData.csv"


def test_wrap_notes_and_switch(capsys, monkeypatch):
    monkeypatch.setattr(cs, "ASK", True)
    monkeypatch.setattr(cs, "NOTES", True)
    f = cs.wrap(lambda files, input_fn: files[2])
    assert f(FILES, lambda p: "") == "UmbrellaHandles_long.csv"
    assert "3. UmbrellaHandles.xlsx is a table of counts" in capsys.readouterr().out


def test_cli_choose_file_wrapped():
    assert getattr(cli.choose_file, "_counts_switch", False)
