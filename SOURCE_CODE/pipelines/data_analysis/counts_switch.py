"""Table of counts chosen -> offer the one-row-per-observation copy (Session 53, PR #177).

PR #176 writes <stem>_long.csv next to a table of counts (e.g. a Minitab sheet saved
as .xlsx) BEFORE the file list is shown, so both files are in the same list. Under the
list a [COUNTS] line names the file to choose. If the user still picks the counts table,
this asks whether to use the _long.csv copy instead (Enter = yes, no restart needed);
on "n" it reminds how to get it later: stop, run the app again, choose that number.
Only file names are printed, never cell values.
"""
from __future__ import annotations

import functools
from pathlib import Path

ASK = True
NOTES = True
LONG_SUFFIX = "_long.csv"
RERUN = r".venv\Scripts\python.exe SOURCE_CODE\main.py --mode data_analysis"


def _name(x):
    return Path(str(x)).name


def counts_pairs(files):
    """[(list number of counts table, its name, list number of _long.csv, its name)]."""
    names = [_name(f) for f in files or []]
    low = {n.lower(): i for i, n in enumerate(names)}
    out = []
    for i, n in enumerate(names):
        p = Path(n)
        if p.suffix.lower() not in (".xlsx", ".csv") or n.lower().endswith(LONG_SUFFIX):
            continue
        j = low.get((p.stem + LONG_SUFFIX).lower())
        if j is not None:
            out.append((i + 1, n, j + 1, names[j]))
    return out


def notes(pairs):
    return [f"[COUNTS] {i}. {c} is a table of counts - for Comparison / Effect size / "
            f"chi-square choose {j}. {lg}" for i, c, j, lg in pairs]


def reminder(c, j, lg):
    return [
        f"[COUNTS] REMINDER: {c} is a table of counts; Comparison, Effect size and "
        "chi-square on it are NOT valid.",
        f"[COUNTS] The app already made {lg} (one row per observation) - it is file {j} in the list.",
        "[COUNTS] To use it: type 0 at the analysis menu to stop, run the app again "
        f"({RERUN}) and choose {j}.",
    ]


def _swap(res, long_name):
    if isinstance(res, Path):
        return res.with_name(long_name)
    s = str(res)
    if s == _name(s):
        return long_name
    return str(Path(s).with_name(long_name))


def offer(res, pairs, input_fn=input, say=print, ask=None):
    """Return the file to use: the _long.csv copy if accepted, else the choice unchanged."""
    ask = ASK if ask is None else ask
    if not isinstance(res, (str, Path)) or not pairs:
        return res
    hit = next((p for p in pairs if p[1].lower() == _name(res).lower()), None)
    if hit is None:
        return res
    _, c, j, lg = hit
    if ask:
        try:
            ans = str(input_fn(f"[COUNTS] {c} is a table of counts. Use {lg} instead "
                               "(one row per observation, needed for chi-square)? "
                               "(Enter = yes, n = keep the counts table): ")).strip().lower()
        except EOFError:
            ans = "n"
        if ans in ("", "y", "yes"):
            say(f"[COUNTS] using {lg}")
            return _swap(res, lg)
    for line in reminder(c, j, lg):
        say(line)
    return res


def _find(args, kwargs):
    vals = list(args) + list(kwargs.values())
    files = next((v for v in vals if isinstance(v, (list, tuple)) and v
                  and all(isinstance(x, (str, Path)) for x in v)), None)
    if files is None:
        d = next((Path(str(v)) for v in vals if isinstance(v, (str, Path)) and str(v)
                  and Path(str(v)).is_dir()), None)
        if d is not None:
            files = sorted((p.name for p in d.iterdir()
                            if p.suffix.lower() in (".csv", ".xlsx")
                            and not p.name.startswith((".", "~$"))), key=str.lower)
    fn = kwargs.get("input_fn") or next((v for v in args if callable(v)), input)
    return files, fn


def wrap(orig):
    if getattr(orig, "_counts_switch", False):
        return orig

    @functools.wraps(orig)
    def choose_file(*args, **kwargs):
        files, fn = _find(args, kwargs)
        pairs = counts_pairs(files)
        if NOTES:
            for line in notes(pairs):
                print(line)
        res = orig(*args, **kwargs)
        return offer(res, pairs, fn)

    choose_file._counts_switch = True
    return choose_file
