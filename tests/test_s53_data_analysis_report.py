"""Session 53 B7: data_analysis report files (report.py).

Pinned:
- At least one analysis -> output/data_analysis/<run_id>/report.md, .html
  and .docx; the .html is opened in the browser once. No analysis -> no
  report and no output run folder.
- analysis_menu returns [(name, lines)], one per analysis that ran.
- The report holds the run id, the file name, the column table, every
  analysis in order and the limitations from readme section 4.
- No single cell value and no folder path in any of the three files.
- HTML is escaped; characters Word cannot hold are left out; a .docx error
  keeps the .md and .html.
- tests/conftest.py: no test opens a real browser window (browser_opened).
"""
from datetime import datetime
from pathlib import Path

import main

ROOT = Path(main.__file__).resolve().parents[1]
README = ROOT / "Readme" / "readme_data_analysis_pipeline.txt"
ARCH = ROOT / "docs" / "project" / "architecture.md"
NOW = datetime(2026, 11, 28, 9, 30, 0)
RUN_ID = "20261128_093000"
BOTH = ["1", "1", "2", "2", "1", "2", "0"]   # Comparison, Effect size, stop


def _r():
    from pipelines.data_analysis import report
    return report


def _cli():
    from pipelines.data_analysis import cli
    return cli


def _csv(col="weight"):
    rows = [f"{col},group"]
    for i in range(12):
        rows.append(f"{60.5 + i * 1.25 + (3 if i % 2 else 0)},{'AB'[i % 2]}")
    return "\n".join(rows) + "\n"


def _put(base, text, name="data.csv"):
    folder = base / "input" / "data_analysis"
    folder.mkdir(parents=True, exist_ok=True)
    p = folder / name
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return p


def _run_cli(base, text, answers):
    _put(base, text)
    answers = list(answers)

    def fake_input(prompt):
        if not answers:
            raise AssertionError(f"unexpected question: {prompt}")
        return answers.pop(0)

    lines = []
    _cli().run(base, say=lines.append, input_fn=fake_input, now=NOW)
    return "\n".join(lines)


def _out(base):
    return base / "output" / "data_analysis" / RUN_ID


def _text(p):
    with open(p, encoding="utf-8", newline="") as f:
        return f.read()


def _docx_text(p):
    import docx
    return "\n".join(par.text for par in docx.Document(str(p)).paragraphs)


def _menu(base, answers):
    from pipelines.data_analysis import table
    df = table.read_table(_put(base, _csv()))
    answers = list(answers)
    return _cli().analysis_menu(df, input_fn=lambda prompt: answers.pop(0),
                                say=lambda msg="": None)


# --- the menu -------------------------------------------------------------------

def test_menu_returns_one_block_per_analysis(tmp_path):
    blocks = _menu(tmp_path, BOTH)
    assert [name for name, _ in blocks] == ["Comparison", "Effect size"]
    assert blocks[0][1][0].startswith("Comparison:") and "weight" in blocks[0][1][0]
    assert blocks[1][1][0].startswith("Effect size:") and "weight" in blocks[1][1][0]


def test_menu_leaves_out_an_analysis_that_did_not_run(tmp_path):
    assert _menu(tmp_path, ["1", "1", "1", "0"]) == []


# --- the run --------------------------------------------------------------------

def test_run_writes_the_three_report_files(tmp_path):
    _run_cli(tmp_path, _csv(), BOTH)
    for n in ("report.md", "report.html", "report.docx"):
        assert (_out(tmp_path) / n).is_file()


def test_end_message_names_the_report_files(tmp_path):
    out = _run_cli(tmp_path, _csv(), BOTH)
    assert f"Report: output/data_analysis/{RUN_ID}/report.html (also .md, .docx)" in out
    assert "come in the next update" not in out


def test_run_log_records_the_report(tmp_path):
    _run_cli(tmp_path, _csv(), BOTH)
    log = _text(tmp_path / "reports" / "data_analysis" / RUN_ID / "run.log")
    assert f"Report: output/data_analysis/{RUN_ID}/report.html" in log


def test_browser_opens_the_html_once(tmp_path, browser_opened):
    _run_cli(tmp_path, _csv(), BOTH)
    assert browser_opened == [(_out(tmp_path) / "report.html").resolve().as_uri()]


def test_no_analysis_writes_no_report(tmp_path, browser_opened):
    out = _run_cli(tmp_path, _csv(), ["0"])
    assert "No analysis was run, so no report was written." in out
    assert not _out(tmp_path).exists()
    assert browser_opened == []


# --- what the files hold --------------------------------------------------------

def test_markdown_holds_run_table_analyses_and_limits(tmp_path):
    _run_cli(tmp_path, _csv(), BOTH)
    md = _text(_out(tmp_path) / "report.md")
    for s in ("# Data analysis report", f"Run {RUN_ID}, written 2026-11-28 09:30",
              "Data: data.csv", "## The table", "## 1. Comparison",
              "## 2. Effect size", "## Limitations",
              "- The random forest is exploratory."):
        assert s in md
    assert (md.index("## The table") < md.index("## 1. Comparison")
            < md.index("## 2. Effect size") < md.index("## Limitations"))


def test_report_files_hold_no_folder_path(tmp_path):
    _run_cli(tmp_path, _csv(), BOTH)
    o = _out(tmp_path)
    for t in (_text(o / "report.md"), _text(o / "report.html"),
              _docx_text(o / "report.docx")):
        assert str(tmp_path) not in t and tmp_path.as_posix() not in t


def test_html_is_escaped(tmp_path):
    _run_cli(tmp_path, _csv("dose<mg>"), BOTH)
    h = _text(_out(tmp_path) / "report.html")
    assert h.startswith("<!DOCTYPE html>") and "<pre>" in h
    assert "dose&lt;mg&gt;" in h and "dose<mg>" not in h


def test_docx_holds_the_same_lines(tmp_path):
    _run_cli(tmp_path, _csv(), BOTH)
    t = _docx_text(_out(tmp_path) / "report.docx")
    md = _text(_out(tmp_path) / "report.md")
    first = next(line for line in md.splitlines() if line.startswith("Comparison: "))
    assert first in t and "Limitations" in t and "Data analysis report" in t


def test_docx_uses_a_fixed_width_font(tmp_path):
    import docx
    _run_cli(tmp_path, _csv(), BOTH)
    d = docx.Document(str(_out(tmp_path) / "report.docx"))
    fonts = {r.font.name for p in d.paragraphs for r in p.runs
             if r.text.startswith("Comparison: ")}
    assert fonts == {"Consolas"}


def test_docx_error_keeps_md_and_html(tmp_path, monkeypatch):
    def boom(*a, **k):
        raise RuntimeError("disk full")

    monkeypatch.setattr(_r(), "write_docx", boom)
    out = _run_cli(tmp_path, _csv(), BOTH)
    o = _out(tmp_path)
    assert (o / "report.md").is_file() and (o / "report.html").is_file()
    assert not (o / "report.docx").exists()
    assert "Could not write report.docx (disk full)" in out
    assert "report.html (also .md)" in out


# --- the writer on its own ------------------------------------------------------

def test_characters_word_cannot_hold_are_left_out(tmp_path):
    paths = _r().write_report(tmp_path, RUN_ID, "a.csv", ["col a\x01b"],
                              [("Comparison", ["x\x0by"])], limits=["one"],
                              log=lambda m: None)
    assert paths["docx"] is not None
    t = _docx_text(paths["docx"])
    assert "col ab" in t and "xy" in t
    assert "\x01" not in _text(paths["md"])


def test_code_fence_outlasts_backticks_in_a_name(tmp_path):
    paths = _r().write_report(tmp_path, RUN_ID, "a.csv", ["a ```b``` c"], [],
                              limits=[], log=lambda m: None)
    assert "````text\na ```b``` c\n````" in _text(paths["md"])


def test_limitations_come_from_readme_section_4():
    limits = _r().limitations()
    assert any(x.startswith("The random forest is exploratory.") for x in limits)
    assert any(x.startswith("The report repeats the screen lines") for x in limits)
    assert all("\n" not in x for x in limits)


def test_limitations_without_the_readme(tmp_path):
    assert _r().limitations(tmp_path / "missing.txt") == [
        "See Readme/readme_data_analysis_pipeline.txt, section 4."]


# --- privacy and repeatability --------------------------------------------------

def test_report_never_shows_a_single_cell(tmp_path):
    text = ("name,weight,group\nZebedee Quill,123.456,A\nAnn Lee,80.5,A\n"
            "Bo Chan,70.25,B\nCy Wu,90.75,B\n")
    _run_cli(tmp_path, text, ["1", "2", "3", "2", "2", "3", "0"])
    o = _out(tmp_path)
    files = [_text(o / "report.md"), _text(o / "report.html"),
             _docx_text(o / "report.docx")]
    assert "Rank-biserial r" in files[0]
    for t in files:
        for secret in ("Zebedee", "123.456", "101.98"):
            assert secret not in t


def test_same_table_and_answers_give_the_same_report(tmp_path):
    _run_cli(tmp_path / "a", _csv(), BOTH)
    _run_cli(tmp_path / "b", _csv(), BOTH)
    for n in ("report.md", "report.html"):
        assert _text(_out(tmp_path / "a") / n) == _text(_out(tmp_path / "b") / n)


# --- docs and the browser guard -------------------------------------------------

def test_readme_describes_the_report_files():
    flat = " ".join(_text(README).split())
    for s in ("3.11 Report files", "report.md, report.html and report.docx",
              "opens in the browser", "No folder path is written", "Consolas",
              "B7 (report files)"):
        assert s in flat
    assert "Planned: B7" not in flat


def test_architecture_marks_the_report_built():
    t = _text(ARCH)
    assert "(B7, built)" in t and "(planned, B7)" not in t
    assert "report.md, report.html (opened in the browser), report.docx" in t


def test_conftest_keeps_tests_from_opening_a_browser(browser_opened):
    import webbrowser
    assert webbrowser.open("file:///C:/nowhere/report.html") is True
    assert browser_opened == ["file:///C:/nowhere/report.html"]
