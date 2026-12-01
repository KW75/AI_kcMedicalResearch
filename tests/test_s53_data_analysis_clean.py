import sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "SOURCE_CODE"))
from pipelines.data_analysis import clean, coding  # noqa: E402


def test_faam_word_to_score_and_not_applicable():
    df = pd.DataFrame({"Case_id": [1, 2, 3], "wk16_FAAM27": ["3", "毫不困難", "不適用"]})
    out, ch = clean.normalize(df)
    assert list(out["wk16_FAAM27"])[:2] == ["3", 4] and out["wk16_FAAM27"][2] is None
    assert {c["rule"] for c in ch} == {"FAAM answer word -> score", "FAAM 'not applicable' -> missing"}
    assert ch[0]["row"] == "Case_id 2"


def test_several_amounts_summed_in_number_column():
    df = pd.DataFrame({"v": ["1", "2", "皮膚科 (1)／內科 (1)／精神科 (1)"],
                       "c": ["3000", "1240", "大腸 (1750) 耳鼻喉 (30)"],
                       "t": ["500", "120", "中藥 （120）／針灸 （120）／跌打（300）"]})
    out, _ = clean.normalize(df)
    assert out["v"][2] == 3 and out["c"][2] == 1780 and out["t"][2] == 540


def test_range_to_missing_only_in_number_column():
    df = pd.DataFrame({"s": ["80", "90", "30-40"], "txt": ["a", "b", "30-40"]})
    out, ch = clean.normalize(df)
    assert out["s"][2] is None and out["txt"][2] == "30-40"
    assert len(ch) == 1


def test_text_column_amounts_not_summed():
    df = pd.DataFrame({"name": ["眼科", "牙科", "A (1)／B (2)"]})
    out, ch = clean.normalize(df)
    assert out["name"][2] == "A (1)／B (2)" and ch == []


def test_out_of_code_number_set_missing_with_changes():
    df = pd.DataFrame({"Case_id": [1, 2, 3], "wk52_UHS": ["有 (1)", "沒有 (0)", "95.0"]})
    ch = []
    out, notes = coding.apply_coding(df, {}, ch)
    assert list(out["wk52_UHS"])[:2] == [1, 0] and pd.isna(out["wk52_UHS"][2])
    assert ch[0]["row"] == "Case_id 3" and "missing" in ch[0]["rule"]


def test_to_numbers():
    df = pd.DataFrame({"a": ["80", "90", None], "b": ["x", "1", None]})
    out, n = clean.to_numbers(df)
    assert n == 1 and out["a"].dtype.kind == "f" and out["b"][0] == "x"


def test_folder_run_writes_cleaned_copy_and_log(tmp_path):
    folder = tmp_path / "input" / "data_analysis"
    folder.mkdir(parents=True)
    src = folder / "d.xlsx"
    df = pd.DataFrame({"Case_id": [1, 2], "wk16_FAAM27": ["3", "毫不困難"]})
    df.to_excel(src, index=False)
    said = []
    out = coding.apply_folder_codebooks(df, folder, said.append, source=src)
    assert list(out["wk16_FAAM27"]) == [3, 4]
    cleaned = list((tmp_path / "output" / "data_analysis" / "cleaned").glob("*_d_cleaned.xlsx"))
    logs = list((tmp_path / "reports" / "data_analysis" / "cleaning").glob("*_cleaning_log.csv"))
    assert len(cleaned) == 1 and len(logs) == 1
    assert "毫不困難" in logs[0].read_text(encoding="utf-8-sig")
    assert not any("毫不困難" in s for s in said)  # counts only on screen
    assert pd.read_excel(src)["wk16_FAAM27"].tolist() == ["3", "毫不困難"]  # source unchanged


def test_cli_passes_source():
    t = (Path(__file__).resolve().parents[1] / "SOURCE_CODE/pipelines/data_analysis/cli.py").read_text(encoding="utf-8")
    assert "source=_Path(" in t
