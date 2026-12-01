"""Tables of counts, e.g. Minitab worksheets saved as .xlsx (Session 53, PR #176).

Comparison and chi-square need one row per item.  A table of counts (first
column = row labels, other cells = numbers of items, like UmbrellaHandles:
machines x shifts) is expanded to <name>_long.csv when the file list is made,
and choosing the counts table itself prints a reminder that analyses on it are
not valid.  A Total row / column is left out.  The original file is never
changed.  Only names and counts are printed.  Active in the app; under pytest
only when FORCE is True, so older tests see the old behaviour.
"""
from __future__ import annotations

import functools
import inspect
import sys
from pathlib import Path

import pandas as pd

FORCE = False
SUFFIX = "_long.csv"
SKIP_STEMS = ("_long", "_with_names")
READ_EXT = (".csv", ".xlsx")
MAX_ROWS = 30
MAX_COLS = 30
MIN_MEAN = 5
MAX_TOTAL = 1_000_000
MAX_XLSX_BYTES = 5_000_000
TOTAL_WORDS = {"total", "totals", "all", "sum", "grand total", "合計", "總計"}


def active():
    return FORCE or "pytest" not in sys.modules


def _is_total(v):
    return str(v).strip().lower() in TOTAL_WORDS


def _txt(v):
    try:
        f = float(v)
        return str(int(f)) if f.is_integer() else str(v)
    except (TypeError, ValueError):
        return str(v)


def counts_shape(df):
    """(label column, count columns, total rows/columns left out) if df looks like a table of counts, else None."""
    if not isinstance(df, pd.DataFrame) or df.shape[1] < 3:
        return None
    label = df.columns[0]
    rest = [c for c in df.columns[1:] if not _is_total(c)]
    body = df[~df[label].map(_is_total)]
    if not (2 <= len(body) <= MAX_ROWS) or not (2 <= len(rest) <= MAX_COLS):
        return None
    lab = body[label]
    if lab.isna().any() or not lab.is_unique:
        return None
    total = 0.0
    for c in rest:
        s = pd.to_numeric(body[c], errors="coerce")
        if s.isna().any() or (s < 0).any() or not bool(((s % 1) == 0).all()):
            return None
        total += float(s.sum())
    if total / (len(body) * len(rest)) < MIN_MEAN or total > MAX_TOTAL:
        return None
    dropped = (len(df) - len(body)) + (df.shape[1] - 1 - len(rest))
    return label, rest, dropped


def _header_name(rest, label):
    words = [str(c).split() for c in rest]
    last = {w[-1].lower() for w in words if w}
    if len(last) == 1 and all(words):
        w = next(iter(last))
        if not w.isdigit() and w.capitalize() != str(label):
            return w.capitalize()
    return "Category" if str(label) != "Category" else "Column category"


def expand(df, label, rest):
    """One row per item from a table of counts."""
    body = df[~df[label].map(_is_total)][[label] + list(rest)]
    var = _header_name(rest, label)
    long = body.melt(id_vars=[label], value_vars=list(rest), var_name=var, value_name="_n")
    n = pd.to_numeric(long["_n"]).astype(int).to_numpy()
    long = long.loc[long.index.repeat(n)].drop(columns="_n").reset_index(drop=True)
    if pd.to_numeric(body[label], errors="coerce").notna().all():
        long[label] = [f"{label} {_txt(v)}" for v in long[label]]
    else:
        long[label] = long[label].astype(str)
    long[var] = long[var].astype(str)
    return long


def _read_small(p):
    if p.suffix.lower() == ".csv":
        return pd.read_csv(p, nrows=MAX_ROWS + 3, encoding="utf-8-sig", encoding_errors="replace")
    if p.stat().st_size > MAX_XLSX_BYTES:
        return None
    try:
        from openpyxl import load_workbook
        wb = load_workbook(p, read_only=True, data_only=True)
        try:
            ws = wb.worksheets[0]
            if (ws.max_row or 0) > MAX_ROWS + 3 or (ws.max_column or 0) > MAX_COLS + 3:
                return None
        finally:
            wb.close()
    except ImportError:
        pass
    return pd.read_excel(p, sheet_name=0, nrows=MAX_ROWS + 3)


def prepare_folder(folder, echo=print):
    """Write <name>_long.csv for every table of counts in the folder; return the screen lines."""
    msgs = []
    try:
        folder = Path(folder)
        files = sorted(p for p in folder.iterdir()
                       if p.is_file() and not p.name.startswith((".", "~$")) and p.suffix.lower() in READ_EXT
                       and not p.stem.lower().endswith(SKIP_STEMS))
    except Exception:
        return msgs
    for p in files:
        try:
            df = _read_small(p)
            shape = counts_shape(df) if df is not None else None
        except Exception:
            continue
        if not shape:
            continue
        label, rest, dropped = shape
        out = p.with_name(p.stem + SUFFIX)
        try:
            if out.exists() and out.stat().st_mtime >= p.stat().st_mtime:
                msgs.append(f"[COUNTS] {out.name} is up to date (one row per item, from the table of counts "
                            f"{p.name}) - choose it for Comparison / chi-square")
                continue
            long = expand(df, label, rest)
            long.to_csv(out, index=False, encoding="utf-8-sig")
            msgs.append(f"[COUNTS] {p.name} is a table of counts (each cell = number of items, e.g. a Minitab "
                        f"worksheet saved as .xlsx); Comparison and chi-square need one row per item")
            msgs.append(f"[COUNTS] -> {out.name}: {len(long)} rows, columns {label} and {long.columns[1]}; "
                        f"choose it in the file list. Your original file was not changed")
            if dropped:
                msgs.append(f"[COUNTS] total row/column left out ({dropped})")
            msgs.append(f"[COUNTS] if {p.name} is not a table of counts, ignore {out.name} and delete it")
        except Exception as e:
            msgs.append(f"[COUNTS] {p.name} not expanded: {type(e).__name__}: {e}")
    for m in msgs:
        echo(m)
    return msgs


def reminder(df, source):
    src = Path(source)
    if src.stem.lower().endswith(SKIP_STEMS) or not counts_shape(df):
        return []
    out = src.with_name(src.stem + SUFFIX)
    return [f"[COUNTS] REMINDER: {src.name} holds counts (each cell = number of items), not one row per item.",
            f"[COUNTS] Comparison / Effect size / chi-square on this table are NOT valid. Type 0 to stop, "
            f"start again and choose {out.name} (made automatically when the file list is shown)."]


def _target(result, args):
    if isinstance(result, pd.DataFrame):
        return result
    if isinstance(result, (tuple, list)) and result and isinstance(result[0], pd.DataFrame):
        return result[0]
    if args and isinstance(args[0], pd.DataFrame):
        return args[0]
    return None


def extend_prepare(fn):
    """Wrap pairs.prepare_folder: tables of counts are expanded after the .data + .names pairs."""
    if getattr(fn, "_pr176", False):
        return fn

    @functools.wraps(fn)
    def wrapper(folder, *args, **kwargs):
        result = fn(folder, *args, **kwargs)
        if active():
            echo = kwargs.get("echo", args[0] if args else print)
            try:
                prepare_folder(folder, echo=echo)
            except Exception as e:
                print(f"[COUNTS] skipped: {type(e).__name__}: {e}")
        return result

    wrapper._pr176 = True
    return wrapper


def extend_load(fn):
    """Wrap coding.apply_folder_codebooks: reminder when the loaded table is a table of counts."""
    if getattr(fn, "_pr176", False):
        return fn
    try:
        sig = inspect.signature(fn)
    except (TypeError, ValueError):
        sig = None

    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        result = fn(*args, **kwargs)
        if not active():
            return result
        try:
            source = sig.bind_partial(*args, **kwargs).arguments.get("source") if sig else kwargs.get("source")
            if source is not None:
                for ln in reminder(_target(result, args), source):
                    print(ln)
        except Exception:
            pass
        return result

    wrapper._pr176 = True
    return wrapper
