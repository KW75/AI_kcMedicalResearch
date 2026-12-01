"""Tests for PR #176 (Session 53): tables of counts, '#2' answers."""
import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "SOURCE_CODE"))
DA = ROOT / "SOURCE_CODE" / "pipelines" / "data_analysis"
from pipelines.data_analysis import column_prompts as cp  # noqa: E402
from pipelines.data_analysis import counts  # noqa: E402
from pipelines.data_analysis import menu_extra as mx  # noqa: E402

UMB = pd.DataFrame({"Machine ID": [1, 2, 3], "1st shift": [48, 76, 36],
                    "2nd shift": [47, 47, 40], "3rd shift": [48, 32, 34]})
QUIET = lambda *a, **k: None  # noqa: E731
SHIFTS = ["1st shift", "2nd shift", "3rd shift"]


def test_counts_shape():
    assert counts.counts_shape(UMB) == ("Machine ID", SHIFTS, 0)
    assert counts.counts_shape(UMB.assign(**{"1st shift": [48.5, 76, 36]})) is None
    assert counts.counts_shape(pd.DataFrame({"g": ["a", "b"], "x": [10, 20]})) is None
    assert counts.counts_shape(pd.DataFrame({"g": ["a", "a"], "x": [10, 20], "y": [10, 20]})) is None
    assert counts.counts_shape(pd.DataFrame({"id": range(100), "a": [10] * 100, "b": [10] * 100})) is None


def test_expand():
    long = counts.expand(UMB, "Machine ID", SHIFTS)
    assert len(long) == 408 and list(long.columns) == ["Machine ID", "Shift"]
    assert pd.crosstab(long["Machine ID"], long["Shift"]).loc["Machine ID 2", "1st shift"] == 76


def test_total_row_and_column_left_out():
    df = UMB.copy()
    df["Total"] = df[SHIFTS].sum(axis=1)
    df.loc[len(df)] = ["Total", 160, 134, 114, 408]
    label, rest, dropped = counts.counts_shape(df)
    assert rest == SHIFTS and dropped == 2
    assert len(counts.expand(df, label, rest)) == 408


def test_prepare_folder(tmp_path):
    UMB.to_csv(tmp_path / "u.csv", index=False)
    pd.DataFrame({"a": [1.5, 2.5], "b": [3.5, 4.5], "c": [1.1, 2.2]}).to_csv(tmp_path / "d.csv", index=False)
    msgs = counts.prepare_folder(tmp_path, echo=QUIET)
    assert (tmp_path / "u_long.csv").exists() and not (tmp_path / "d_long.csv").exists()
    assert any("table of counts" in m for m in msgs)
    assert any("up to date" in m for m in counts.prepare_folder(tmp_path, echo=QUIET))
    assert not (tmp_path / "u_long_long.csv").exists()


def test_prepare_folder_xlsx(tmp_path):
    pytest.importorskip("openpyxl")
    UMB.to_excel(tmp_path / "u.xlsx", index=False)
    counts.prepare_folder(tmp_path, echo=QUIET)
    long = pd.read_csv(tmp_path / "u_long.csv", encoding="utf-8-sig")
    assert len(long) == 408 and list(long.columns) == ["Machine ID", "Shift"]


def test_reminder(monkeypatch, capsys, tmp_path):
    monkeypatch.setattr(counts, "FORCE", True)

    def load(df, folder, source=None):
        return df

    w = counts.extend_load(load)
    w(UMB.copy(), tmp_path, source=tmp_path / "u.xlsx")
    assert "NOT valid" in capsys.readouterr().out
    w(pd.DataFrame({"x": [1.5, 2.5]}), tmp_path, source=tmp_path / "v.csv")
    assert capsys.readouterr().out == ""


def test_prepare_hook(monkeypatch, tmp_path):
    from pipelines.data_analysis import cli, pairs  # noqa: F401
    monkeypatch.setattr(counts, "FORCE", True)
    UMB.to_csv(tmp_path / "u.csv", index=False)
    pairs.prepare_folder(tmp_path, echo=QUIET)
    assert (tmp_path / "u_long.csv").exists()
    assert getattr(pairs.prepare_folder, "_pr176", False)


def test_hash_numbers():
    assert cp.resolve("#2", ["a", "b"]) == 1
    assert cp._clean(" # 3 ") == "3" and cp._clean("age") == "age"
    assert mx._resolve("#2", ["a", "b"]) == 1


def test_minitab_hint():
    from pipelines.data_analysis import cli
    assert "Minitab" in cli.MINITAB_HINT


def test_cancel_message_in_cli():
    assert "Cancelled (0) - back to the menu." in (DA / "cli.py").read_text(encoding="utf-8")
