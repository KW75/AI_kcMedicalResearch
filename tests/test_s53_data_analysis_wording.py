"""Tests for the PR #172 wording changes (Session 53)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "SOURCE_CODE"))
DA = ROOT / "SOURCE_CODE" / "pipelines" / "data_analysis"


def test_prompts_show_range():
    src = (DA / "cli.py").read_text(encoding="utf-8")
    assert "File number (1-{len(" in src and "Sheet number (1-{len(" in src


def test_describe_folder(tmp_path):
    from pipelines.data_analysis import folder_notes
    for n in ["a.xlsx", "a.study.json", "code.docx", "w.data", "w.names", "w_with_names.csv", "old.xls", "misc.txt"]:
        (tmp_path / n).write_text("1,2\n", encoding="utf-8")
    used, other = folder_notes.describe(tmp_path, ["a.xlsx", "w_with_names.csv"],
                                        ["a.study.json", "code.docx", "misc.txt", "old.xls", "w.data", "w.names"])
    text = "\n".join(used)
    assert "settings for a.xlsx" in text and "codebook" in text
    assert "w.data + w.names" in text and "combined into w_with_names.csv" in text
    assert other == ["misc.txt", "old.xls"]


def test_study_quiet_flag():
    src = (DA / "study.py").read_text(encoding="utf-8")
    assert '_PR172["quiet"] = not _pr171_save' in src
