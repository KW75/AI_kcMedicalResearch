"""Automatic cleaning (normalize) for data_analysis.

Fixed rules, every change recorded (column, row, old, new, rule):
- FAAM answer words -> score (codebook scale); 'not applicable' -> missing.
- In a mostly-number column: a cell with several bracketed amounts -> their sum;
  a range such as '30-40' -> missing (not one value).
- Columns whose values are all numbers or number text -> numbers.
Anything else is left unchanged. The source file is never modified.
"""
import numbers
import re

FAAM_LABELS = {"沒有困難": 4, "毫不困難": 4, "有點困難": 3, "中度困難": 2,
               "極度困難": 1, "無法做到": 0}
NA_LABELS = {"不適用", "NA", "N/A", "n/a", "na"}
_NUM = re.compile(r"^\s*-?\d+(?:\.\d+)?\s*$")
_BRACKET_NUM = re.compile(r"[(（]\s*(-?\d+(?:\.\d+)?)\s*[)）]")
_RANGE = re.compile(r"^\s*\d+(?:\.\d+)?\s*[-–~至]\s*\d+(?:\.\d+)?\s*$")


def _num(s):
    f = float(s)
    return int(f) if f.is_integer() else f


def _is_number(v):
    if isinstance(v, str):
        return bool(_NUM.match(v))
    return isinstance(v, numbers.Number) and not isinstance(v, bool)


def row_id(df, i):
    if "Case_id" in df.columns:
        v = df.at[i, "Case_id"]
        try:
            v = _num(v)
        except (TypeError, ValueError):
            pass
        return f"Case_id {v}"
    return f"row {df.index.get_loc(i) + 2}"


def normalize(df):
    """Return (df, changes)."""
    changes = []
    df = df.copy()
    for col in df.columns:
        name = str(col)
        s = df[col]
        vals = list(s.dropna())
        texts = [(i, v) for i, v in s.items() if isinstance(v, str)]
        if not texts:
            continue
        is_faam_item = "FAAM" in name and "Score" not in name
        mostly_num = bool(vals) and sum(_is_number(v) for v in vals) / len(vals) >= 0.5
        for i, v in texts:
            t = v.strip()
            rule, new, to_na = None, None, False
            if is_faam_item and t in FAAM_LABELS:
                rule, new = "FAAM answer word -> score", FAAM_LABELS[t]
            elif is_faam_item and t in NA_LABELS:
                rule, to_na = "FAAM 'not applicable' -> missing", True
            elif mostly_num:
                amounts = _BRACKET_NUM.findall(t)
                if len(amounts) >= 2:
                    rule, new = "several amounts -> sum", _num(sum(float(a) for a in amounts))
                elif _RANGE.match(t):
                    rule, to_na = "range -> missing (not one value)", True
            if rule:
                df.at[i, col] = None if to_na else new
                changes.append({"column": name, "row": row_id(df, i), "old": v,
                                "new": "" if to_na else new, "rule": rule})
    return df, changes


def to_numbers(df):
    """Columns with only numbers / number text -> numeric. Return (df, count)."""
    import pandas as pd
    df = df.copy()
    n = 0
    for col in df.columns:
        vals = df[col].dropna()
        if vals.empty or df[col].dtype != object:
            continue
        if any(isinstance(v, str) for v in vals) and all(_is_number(v) for v in vals):
            df[col] = pd.to_numeric(df[col], errors="coerce")
            n += 1
    return df, n


def write_outputs(df, changes, source):
    """Write cleaned .xlsx (output/) and change list .csv (reports/). Return paths."""
    import csv
    from pathlib import Path
    source = Path(source)
    root = source.resolve().parent.parents[1]
    stamp = __import__("time").strftime("%Y%m%d_%H%M%S")
    out_dir = root / "output" / "data_analysis" / "cleaned"
    log_dir = root / "reports" / "data_analysis" / "cleaning"
    out_dir.mkdir(parents=True, exist_ok=True)
    log_dir.mkdir(parents=True, exist_ok=True)
    xlsx = out_dir / f"{stamp}_{source.stem}_cleaned.xlsx"
    log = log_dir / f"{stamp}_cleaning_log.csv"
    df.to_excel(xlsx, index=False)
    with open(log, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["column", "row", "old", "new", "rule"])
        w.writeheader()
        w.writerows(changes)
    return xlsx, log
