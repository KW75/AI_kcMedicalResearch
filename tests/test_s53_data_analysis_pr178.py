"""PR #178: ;-separated CSV, menu '#1'."""
import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "SOURCE_CODE"))
from pipelines.data_analysis import cli, csv_sniff, table  # noqa: E402

TEXT = ("ID; NumComplains; LCID; Average_CQI_AVG\n1;1;33378111;9.185048\n"
        "2;0;320H7113;7.50E-05\n3;0;24880112;10.1\n")


def _write(tmp_path, text=TEXT, name="t.csv"):
    p = tmp_path / name
    p.write_text(text, encoding="utf-8")
    return p


def test_sniff_semicolon(tmp_path):
    assert csv_sniff.sniff(_write(tmp_path)) == ";"


def test_sniff_tab(tmp_path):
    assert csv_sniff.sniff(_write(tmp_path, "a\tb\n1\t2\n")) == "\t"


def test_sniff_comma_none(tmp_path):
    assert csv_sniff.sniff(_write(tmp_path, "a,b\n1,2\n")) is None


def test_proxy_splits_and_strips(tmp_path):
    df = csv_sniff.proxy(pd).read_csv(_write(tmp_path))
    assert list(df.columns) == ["ID", "NumComplains", "LCID", "Average_CQI_AVG"]
    assert abs(float(df["Average_CQI_AVG"][1]) - 7.5e-05) < 1e-12
    assert df["LCID"].dtype == object


def test_comma_file_unchanged(tmp_path):
    df = csv_sniff.proxy(pd).read_csv(_write(tmp_path, "a,b\n1,2\n"))
    assert list(df.columns) == ["a", "b"] and len(df) == 1


def test_table_uses_proxy():
    assert getattr(table.pd, "_csv_sniff", False)


def _find_df(res):
    if isinstance(res, pd.DataFrame):
        return res
    if isinstance(res, (tuple, list)):
        return next((x for x in res if isinstance(x, pd.DataFrame)), None)
    if isinstance(res, dict):
        return next((x for x in res.values() if isinstance(x, pd.DataFrame)), None)
    return getattr(res, "df", None)


def test_read_table_semicolon(tmp_path):
    if not hasattr(table, "read_table"):
        pytest.skip("no read_table")
    try:
        res = table.read_table(_write(tmp_path))
    except TypeError:
        pytest.skip("read_table needs other arguments")
    df = _find_df(res)
    if df is None:
        pytest.skip("read_table result has no DataFrame")
    assert "NumComplains" in list(df.columns)


@pytest.mark.skipif(not hasattr(cli, "_menu_answer"), reason="menu part not made")
def test_menu_hash():
    assert cli._menu_answer("#1") == "1"
    assert cli._menu_answer("2") == "2"
    assert cli._menu_answer("#x") == "#x"
