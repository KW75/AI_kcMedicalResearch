import sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "SOURCE_CODE"))
from pipelines.data_analysis import coding  # noqa: E402

DOC = "性別 (Sex; 1=F,0=M)\n福利 (wk0_SSA; 0=否，1=是)\n（wk0_GOPC1；0=No;1=Yes）"


def test_parse_half_and_full_width():
    b = coding.parse_codebook(DOC)
    assert b["Sex"] == {1: "F", 0: "M"}
    assert b["wk0_SSA"] == {0: "否", 1: "是"}
    assert b["wk0_GOPC1"] == {0: "No", 1: "Yes"}


def test_wk0_entry_applies_to_other_weeks():
    b = coding.parse_codebook(DOC)
    assert coding.lookup(b, "wk52_GOPC1") == {0: "No", 1: "Yes"}
    assert coding.lookup(b, "wk16_Nothing") is None


def test_label_code_text_becomes_number():
    df = pd.DataFrame({"wk0_UHS": ["有 (1)", "沒有 (0)", None], "t": ["a", "b", None]})
    out, notes = coding.apply_coding(df, {})
    assert list(out["wk0_UHS"].dropna()) == [1, 0]
    assert list(out["t"].dropna()) == ["a", "b"]
    assert any("wk0_UHS" in n for n in notes)


def test_values_outside_codebook_counted_not_printed():
    df = pd.DataFrame({"Sex": [0, 1, 7]})
    _, notes = coding.apply_coding(df, {"Sex": {0: "M", 1: "F"}})
    joined = " ".join(notes)
    assert "Sex (1)" in joined and "7" not in joined.replace("Sex (1)", "")


def test_docx_codebook_in_folder(tmp_path):
    import docx
    d = docx.Document(); d.add_paragraph("性別 (Sex; 1=F,0=M)"); d.save(tmp_path / "code.docx")
    said = []
    out = coding.apply_folder_codebooks(pd.DataFrame({"Sex": [0, 1]}), tmp_path, said.append)
    assert list(out["Sex"]) == [0, 1]
    assert any("code.docx: 1 coded" in s for s in said)


def test_cli_calls_coding_after_read_table():
    t = (Path(__file__).resolve().parents[1] / "SOURCE_CODE/pipelines/data_analysis/cli.py").read_text(encoding="utf-8")
    assert "apply_folder_codebooks" in t


def test_mixed_numbers_and_label_code_text():
    df = pd.DataFrame({"wk16_GOPC1": ["有 (1)", 0, "沒有 (0)", 1, None]})
    out, notes = coding.apply_coding(df, {"wk0_GOPC1": {0: "No", 1: "Yes"}})
    assert list(out["wk16_GOPC1"].dropna()) == [1, 0, 0, 1]
    assert not any("values not in the codebook" in n for n in notes)


def test_mixed_with_other_text_left_alone():
    df = pd.DataFrame({"x": ["有 (1)", 0, "maybe"]})
    out, _ = coding.apply_coding(df, {})
    assert list(out["x"]) == ["有 (1)", 0, "maybe"]


def test_digit_text_with_label_code_text():
    df = pd.DataFrame({"x": ["有 (1)", "0"]})
    out, _ = coding.apply_coding(df, {})
    assert list(out["x"]) == [1, 0]
