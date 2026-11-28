"""Data analysis report files (Session 53, B7).

When the analysis menu closes and at least one analysis ran, cli.py calls
write_report: output/data_analysis/<run_id>/report.md, report.html (opened
in the browser) and report.docx. They hold the run id and time, the file
name (and sheet), the column table, every analysis of the run in the order
it ran (the same lines as the screen and run.log) and the limitations from
section 4 of Readme/readme_data_analysis_pipeline.txt.
Privacy: the lines already follow the screen's rules (no single cell value;
a group under 3 values shows only its n); no folder path is written (on
Windows it shows the user name).
Stdlib only; python-docx is imported lazily and a .docx error keeps the .md
and .html. This is its own small writer: the frozen SaMD report code is not
imported.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

TITLE = "Data analysis report"
README = (Path(__file__).resolve().parents[3] / "Readme"
          / "readme_data_analysis_pipeline.txt")
README_HINT = "See Readme/readme_data_analysis_pipeline.txt, section 4."
LIMITS_HEAD = "4. Honest limitations"
MONO = "Consolas"
# Characters a Word file cannot hold (XML 1.0); left out of all three files.
_NOT_IN_WORD = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ufffe\uffff]")
_CSS = ("body{font-family:Segoe UI,Helvetica,Arial,sans-serif;max-width:60em;"
        "margin:2em auto;padding:0 1em;color:#222;line-height:1.4}"
        "h1{font-size:1.6em}h2{font-size:1.2em;margin-top:1.6em;"
        "border-bottom:1px solid #ccc}"
        "pre{font-family:Consolas,Menlo,monospace;font-size:.9em;"
        "background:#f6f6f6;padding:.8em;overflow-x:auto;white-space:pre}")


def written_at(run_id: str) -> str:
    """'2026-11-28 09:30' from the run id YYYYMMDD_HHMMSS."""
    return (f"{run_id[0:4]}-{run_id[4:6]}-{run_id[6:8]} "
            f"{run_id[9:11]}:{run_id[11:13]}")


def intro(run_id: str, source: str) -> str:
    return (f"Run {run_id}, written {written_at(run_id)}. Data: {source}. "
            "Every number was computed by Python on this machine; no AI model "
            "was used.")


def limitations(path=None) -> list[str]:
    """The bullets of readme section 4, one string each; a hint if the
    readme cannot be read."""
    p = Path(path) if path else README
    try:
        with open(p, encoding="utf-8", newline="") as f:
            lines = f.read().splitlines()
    except OSError:
        return [README_HINT]
    starts = [i for i, line in enumerate(lines) if line == LIMITS_HEAD]
    if not starts:
        return [README_HINT]
    out: list[str] = []
    for line in lines[starts[-1] + 1:]:
        s = line.strip()
        if len(s) >= 3 and set(s) == {"-"}:
            if out:
                break
            continue
        if line.startswith("- "):
            out.append(line[2:].strip())
        elif line.startswith("  ") and out and s:
            out[-1] += " " + s
    return out or [README_HINT]


def _clean(s) -> str:
    return _NOT_IN_WORD.sub("", str(s))


def _fence(lines) -> str:
    longest = max((len(m) for line in lines for m in re.findall(r"`+", line)),
                  default=0)
    return "`" * max(3, longest + 1)


def _parts(table_lines, blocks):
    return [("The table", list(table_lines))] + [
        (f"{i}. {name}", list(lines)) for i, (name, lines) in enumerate(blocks, 1)]


def build_markdown(run_id, source, table_lines, blocks, limits) -> str:
    out = [f"# {TITLE}", "", intro(run_id, source), ""]
    for heading, lines in _parts(table_lines, blocks):
        f = _fence(lines)
        out += [f"## {heading}", "", f + "text", *lines, f, ""]
    out += ["## Limitations", ""] + [f"- {x}" for x in limits]
    return "\n".join(out) + "\n"


def build_html(run_id, source, table_lines, blocks, limits) -> str:
    e = html.escape
    body = [f"<h1>{e(TITLE)}</h1>", f"<p>{e(intro(run_id, source))}</p>"]
    for heading, lines in _parts(table_lines, blocks):
        body.append(f"<h2>{e(heading)}</h2>")
        body.append("<pre>" + e("\n".join(lines)) + "</pre>")
    body.append("<h2>Limitations</h2>")
    body.append("<ul>" + "".join(f"<li>{e(x)}</li>" for x in limits) + "</ul>")
    return ("<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
            f"<title>{e(TITLE)} {e(run_id)}</title>\n<style>{_CSS}</style>\n"
            "</head>\n<body>\n" + "\n".join(body) + "\n</body>\n</html>\n")


def write_docx(path, run_id, source, table_lines, blocks, limits) -> None:
    import docx  # lazy: python-docx
    from docx.shared import Pt

    d = docx.Document()
    d.add_heading(TITLE, level=0)
    d.add_paragraph(intro(run_id, source))
    for heading, lines in _parts(table_lines, blocks):
        d.add_heading(heading, level=1)
        for line in lines or [""]:
            p = d.add_paragraph()
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(line)
            r.font.name = MONO
            r.font.size = Pt(9)
    d.add_heading("Limitations", level=1)
    for x in limits:
        d.add_paragraph(x, style="List Bullet")
    d.save(str(path))


def _write_text(path, text) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def write_report(out_dir, run_id, source, table_lines, blocks, limits=None,
                 log=print) -> dict:
    """report.md, report.html, report.docx in out_dir; a .docx error keeps
    the other two (paths['docx'] is then None)."""
    limits = limitations() if limits is None else limits
    source = _clean(source)
    table_lines = [_clean(x) for x in table_lines]
    blocks = [(_clean(name), [_clean(x) for x in lines]) for name, lines in blocks]
    limits = [_clean(x) for x in limits]
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = {"md": out_dir / "report.md", "html": out_dir / "report.html",
             "docx": out_dir / "report.docx"}
    _write_text(paths["md"], build_markdown(run_id, source, table_lines, blocks, limits))
    _write_text(paths["html"], build_html(run_id, source, table_lines, blocks, limits))
    try:
        write_docx(paths["docx"], run_id, source, table_lines, blocks, limits)
    except Exception as e:  # noqa: BLE001
        log(f"Could not write report.docx ({e}); report.md and report.html written.")
        paths["docx"] = None
    return paths


def open_browser(path, log=print) -> None:
    """Show the report in the default browser (a local file, no server)."""
    try:
        import webbrowser
        webbrowser.open(Path(path).resolve().as_uri())
    except Exception as e:  # noqa: BLE001
        log(f"Could not open the browser ({e}); open report.html yourself.")
