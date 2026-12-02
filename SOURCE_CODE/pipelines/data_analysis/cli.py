"""Data analysis mode (launcher menu 7, Session 53).

Statistics on a table of data. Every number is computed by Python on this
machine; no AI model is called, so the launcher asks for no provider, model
or time limit and main.py runs no cloud gate and checks no API key.

B1: list the .csv and .xlsx files in input/data_analysis/.
B2: pick one file (and sheet), read it, show each column's type with the
reason and its missing values (table.py); save run.log in
reports/data_analysis/<run_id>/.
B3: analysis menu, 1 = Comparison (compare.py): an outcome column across the
groups of a categorical column. Group labels and summaries per group are
printed; a single cell value never is.
B4: 2 = Effect size (effect.py) for the test Comparison picks; a continuous
group with fewer than 3 values shows only its n.
B5: 3 = Correlation (correlate.py): Pearson r or Spearman rho between two
numeric columns, with a 95% CI.
B6: 4 = Random forest (forest.py): one outcome, every other usable column a
predictor; cross-validated scores and permutation importance.
B7 (this step): when the menu closes after at least one analysis, report.py
writes output/data_analysis/<run_id>/report.md, .html (opened in the
browser) and .docx with every analysis of the run.
"""
from __future__ import annotations

from datetime import datetime
from pathlib import Path
from . import study as _study

INPUT_EXT = {".csv", ".xlsx"}
LOCAL_LINE = ("[LOCAL] No AI model is used: every number is computed by "
              "Python on this machine. Your data does not leave it.")
XLS_HINT = " - old Excel format: open it in Excel and save it as .xlsx"
MINITAB_HINT = " - Minitab worksheet: Python cannot read it; in Minitab use File > Save Worksheet As > Excel (*.xlsx)"
MENU_PROMPT = ("Analysis (1 = Comparison, 2 = Effect size, 3 = Correlation, "
               "4 = Random forest, 5 = Trial tables, Enter or 0 = stop): ")
NO_REPORT = "No analysis was run, so no report was written."


def input_dir(base_dir) -> Path:
    return Path(base_dir) / "input" / "data_analysis"


def reports_dir(base_dir) -> Path:
    return Path(base_dir) / "reports" / "data_analysis"


def output_dir(base_dir) -> Path:
    return Path(base_dir) / "output" / "data_analysis"


def new_run_id(now=None) -> str:
    """Run folder name, same shape as SR and SaMD runs: YYYYMMDD_HHMMSS."""
    return (now or datetime.now()).strftime("%Y%m%d_%H%M%S")


def _is_hidden(name: str) -> bool:
    # ~$name.xlsx is the lock file Excel keeps while a workbook is open.
    return name.startswith((".", "~$"))


def list_inputs(folder: Path) -> tuple[list[str], list[str]]:
    """(usable, skipped) file names, sorted without regard to case."""
    usable, skipped = [], []
    try:  # PR #169: data file + description file (e.g. wdbc.data + wdbc.names)
        from . import pairs as _pairs
        _pairs.prepare_folder(folder)
    except Exception as _pair_err:
        print(f"[PAIR] skipped: {_pair_err}")
    for p in sorted(folder.iterdir(), key=lambda q: q.name.lower()):
        if not p.is_file() or _is_hidden(p.name):
            continue
        if p.suffix.lower() in INPUT_EXT:
            usable.append(p.name)
        else:
            skipped.append(p.name)
    return usable, skipped


def choose_file(files, input_fn=input, say=print):
    """One file: used without a question. Several: number, Enter = 1, 0 = stop."""
    if len(files) == 1:
        say(f"Using the only data file: {files[0]}")
        return files[0]
    answer = input_fn(f"File number (1-{len(files)}; Enter = 1, 0 = stop): ").strip()
    if not answer:
        return files[0]
    if answer == "0":
        say("Stopped. Nothing was read.")
        return None
    if answer.isdigit() and 1 <= int(answer) <= len(files):
        return files[int(answer) - 1]
    say(f"Not a valid file number: {answer}. Nothing was read.")
    return None


def choose_sheet(sheets, input_fn=input, say=print):
    """One sheet: used. Several: number, Enter = 1."""
    if len(sheets) == 1:
        return sheets[0]
    say("Sheets in this workbook:")
    for i, name in enumerate(sheets, 1):
        say(f"  {i}. {name}")
    answer = input_fn(f"Sheet number (1-{len(sheets)}; Enter = 1): ").strip()
    if not answer:
        return sheets[0]
    if answer.isdigit() and 1 <= int(answer) <= len(sheets):
        return sheets[int(answer) - 1]
    say(f"Not a valid sheet number: {answer}. Nothing was read.")
    return None


def pick_column(df, prompt, input_fn=input, say=print):
    """A column by its # in the column table; None if the answer is not valid."""
    answer = input_fn(prompt).strip()
    if answer.isdigit() and 1 <= int(answer) <= df.shape[1]:
        return int(answer) - 1
    if str(answer).strip() == "0":  # PR #176: 0 = cancel
        say('Cancelled (0) - back to the menu.')
    else:
        say(f"Not a valid column number: {answer or '(empty)'}.")
    return None


def analysis_menu(df, input_fn=input, say=print, out_dir=None) -> list:
    """1 = Comparison, 2 = Effect size, 3 = Correlation, 4 = Random forest (all
    repeatable); Enter or 0 = stop. Returns [(name, lines)], one per analysis
    that ran, in order (B7: the report)."""
    try:  # PR #170: easier Comparison / Effect size column prompts
        from . import column_prompts as _column_prompts
        input_fn = _column_prompts.wrap(input_fn, df)
    except Exception:
        pass
    input_fn = _study.name_aware(input_fn, df)
    from . import compare, correlate, effect, forest, trial

    blocks = []
    while True:
        say("")
        answer = _menu_answer(input_fn(MENU_PROMPT)).strip()
        if answer in ("", "0"):
            return blocks
        if answer not in ("1", "2", "3", "4", "5"):
            say(f"Not a valid choice: {answer}.")
            continue
        what = {"1": "Comparison", "2": "Effect size", "3": "Correlation",
                "4": "Random forest", "5": "Trial tables"}[answer]
        say(f"{what}: choose the columns by their # in the table above.")
        if answer == "5":
            gi = pick_column(df, "Group column number (2 groups, e.g. the randomised arm): ",
                             input_fn, say)
            if gi is None:
                continue
            try:
                res = trial.trial_tables(df, gi, out_dir=out_dir)
            except compare.CompareError as e:
                say(f"{what} not run: {e}")
                continue
            say("")
            for line in res["lines"]:
                say(line)
            blocks.append((what, list(res["lines"])))
            continue
        if answer == "4":
            oi = pick_column(df, "Outcome column number: ", input_fn, say)
            if oi is None:
                continue
            say(f"Running {forest.N_TREES} trees x {forest.FOLDS} folds; this can take a minute.")
            try:
                res = forest.forest(df, oi)
            except compare.CompareError as e:
                say(f"{what} not run: {e}")
                continue
            say("")
            for line in res["lines"]:
                say(line)
            blocks.append((what, list(res["lines"])))
            continue
        first, second = (("First column number: ", "Second column number: ") if answer == "3"
                         else ("Outcome column number: ",
                               "Group column number (categorical): "))
        oi = pick_column(df, first, input_fn, say)
        if oi is None:
            continue
        gi = pick_column(df, second, input_fn, say)
        if gi is None:
            continue
        if oi == gi:
            say("The two columns must be different." if answer == "3"
                else "Outcome and group must be different columns.")
            continue
        try:
            if answer == "1":
                res = compare.compare(df.iloc[:, oi], df.iloc[:, gi])
            elif answer == "2":
                res = effect.effect(df.iloc[:, oi], df.iloc[:, gi])
            else:
                res = correlate.correlate(df.iloc[:, oi], df.iloc[:, gi])
        except compare.CompareError as e:
            say(f"{what} not run: {e}")
            continue
        say("")
        for line in res["lines"]:
            say(line)
        blocks.append((what, list(res["lines"])))


def _write_log(run_dir: Path, lines) -> Path:
    run_dir.mkdir(parents=True, exist_ok=True)
    p = run_dir / "run.log"
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    return p


def write_report_step(base_dir, run_id, source, table_lines, blocks, show) -> None:
    """B7: report.md, .html and .docx in output/data_analysis/<run_id>/; the
    .html is opened in the browser. An error is printed; run.log is kept."""
    from . import report

    out_dir = output_dir(base_dir) / run_id
    try:
        paths = report.write_report(out_dir, run_id, source, table_lines, blocks,
                                    log=show)
    except Exception as e:  # noqa: BLE001
        show(f"Report not written ({e}); the results are in run.log.")
        return
    show(f"Report: output/data_analysis/{run_id}/report.html (also .md"
         + (", .docx)" if paths["docx"] else ")"))
    report.open_browser(paths["html"], show)


def run(base_dir, *, say=print, input_fn=input, now=None) -> list[str]:
    """List the data files, read the chosen one, describe it, run the menu.

    Returns the usable file names in input/data_analysis/.
    """
    log = []

    def show(msg=""):
        log.append(msg)
        say(msg)

    folder = input_dir(base_dir)
    folder.mkdir(parents=True, exist_ok=True)
    show("")
    show("DATA ANALYSIS")
    show(LOCAL_LINE)
    show("")
    usable, skipped = list_inputs(folder)
    show(f"Folder: {folder}")
    if usable:
        show(f"Data files ({len(usable)}):")
        for i, name in enumerate(usable, 1):
            show(f"  {i}. {name}")
    else:
        show("No .csv or .xlsx file found. Put your data table in the folder above.")
    if skipped:  # PR #172: say what the other files are for
        try:
            from . import folder_notes as _folder_notes
            _used, _other = _folder_notes.describe(folder, usable, skipped)
        except Exception:
            _used, _other = [], list(skipped)
        if _used:
            show("Also in the folder (used automatically, not listed as tables):")
            for _line in _used:
                show(f"  {_line}")
        if _other:
            show(f"Skipped ({len(_other)}; only .csv and .xlsx are read):")
            for name in _other:
                hint = XLS_HINT if name.lower().endswith(".xls") else (MINITAB_HINT if name.lower().endswith((".mwx", ".mtw")) else "")
                show(f"  {name}{hint}")
    if not usable:
        return usable

    name = choose_file(usable, input_fn, show)
    if name is None:
        return usable
    from . import table

    path = folder / name
    sheet = None
    run_id = new_run_id(now)
    run_dir = reports_dir(base_dir) / run_id
    try:
        if path.suffix.lower() == ".xlsx":
            sheet = choose_sheet(table.sheet_names(path), input_fn, show)
            if sheet is None:
                return usable
        df = table.read_table(path, sheet)
        from . import coding as _coding  # data coding (codebook) intake
        from pathlib import Path as _Path
        df = _coding.apply_folder_codebooks(df, _Path(path).parent, say=show, source=_Path(path))
        _study.setup(df, _Path(path).parent, source=_Path(path), say=show)
    except table.TableError as e:
        show(f"Could not read {name}: {e}")
        _write_log(run_dir, log)
        return usable

    show("")
    table_lines = list(table.report_lines(name, df, sheet))
    for line in table_lines:
        show(line)
    blocks = analysis_menu(df, input_fn, show, out_dir=output_dir(base_dir) / run_id)
    show("")
    if blocks:
        source = name if sheet is None else f"{name}, sheet {sheet}"
        write_report_step(base_dir, run_id, source, table_lines, blocks, show)
    else:
        show(NO_REPORT)
    p = _write_log(run_dir, log)
    say(f"Run log: {p}")
    return usable

# ---- PR #173: menu options 6 = Clustering, 7 = Plausible ranges; saved ranges applied when a table is loaded
try:
    from . import menu_extra as _menu_extra
    from . import coding as _menu_extra_coding
    analysis_menu = _menu_extra.extend_menu(analysis_menu)
    _menu_extra_coding.apply_folder_codebooks = _menu_extra.extend_load(_menu_extra_coding.apply_folder_codebooks)
except Exception as _menu_extra_err:
    print(f"[PR173] clustering / plausible ranges not available: {_menu_extra_err}")

# ---- PR #174: one short [CODING] line when a codebook matches no column of the table
try:
    from . import coding_quiet as _coding_quiet
    from . import coding as _coding_quiet_coding
    _coding_quiet_coding.apply_folder_codebooks = _coding_quiet.quiet(_coding_quiet_coding.apply_folder_codebooks)
except Exception as _coding_quiet_err:
    print(f"[PR174] codebook note not available: {_coding_quiet_err}")

# ---- PR #176: tables of counts (e.g. Minitab worksheets saved as .xlsx) -> <name>_long.csv; reminder on load
try:
    from . import counts as _counts
    from . import pairs as _counts_pairs
    from . import coding as _counts_coding
    _counts_pairs.prepare_folder = _counts.extend_prepare(_counts_pairs.prepare_folder)
    _counts_coding.apply_folder_codebooks = _counts.extend_load(_counts_coding.apply_folder_codebooks)
except Exception as _counts_err:
    print(f"[PR176] tables of counts not handled: {_counts_err}")

# PR #177: table of counts chosen -> offer the _long.csv copy, or remind to run again
from . import counts_switch as _counts_switch  # noqa: E402
choose_file = _counts_switch.wrap(choose_file)

# PR #178: the analysis menu also accepts '#1' (same as 1)
def _menu_answer(answer):
    s = str(answer).strip()
    if s.startswith("#") and s[1:].strip().isdigit():
        return s[1:].strip()
    return answer

# PR #179: analysis menu option 8 = Possible causes
from . import causes as _causes  # noqa: E402
analysis_menu = _causes.wrap(analysis_menu)
