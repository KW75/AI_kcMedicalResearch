"""Data coding (codebook) intake for data_analysis.

Reads a codebook (.docx/.md/.txt) next to the data file and applies it.
Pattern in the codebook: (var; 1=label, 0=label) in half- or full-width
brackets. A wk0_ entry also applies to every other wkN_ prefix.

Text cells 'label (n)' (e.g. '有 (1)') become the number n, but only when the
label has no digits and the cell has one bracket. A bare label ('有') takes the
code that label has everywhere else in the file, if that code is unique.
A column with any other text is left unchanged (and flagged by the table).
apply_folder_codebooks also runs clean.normalize first and, when a change list
is kept, sets numbers outside a column's label codes to missing.
No cell value is ever printed: only column names and counts.
"""
import numbers
import re
from collections import Counter
from pathlib import Path

CODEBOOK_SUFFIXES = (".docx", ".md", ".txt")
_ENTRY = re.compile(r"[(（]\s*([A-Za-z][\w+]*)\s*[;；]\s*([^()（）]*?=[^()（）]*)[)）]")
_PAIR = re.compile(r"^\s*(-?\d+(?:\.\d+)?)\s*=\s*(.+?)\s*$")
_LABEL_CODE = re.compile(r"^\s*([^\d()（）／/,，;；]+?)\s*[(（]\s*(-?\d+(?:\.\d+)?)\s*[)）]\s*$")
_PLAIN_NUM = re.compile(r"^\s*-?\d+(?:\.\d+)?\s*$")
_WK = re.compile(r"^wk\d+(?=[_A-Za-z])")


def find_codebooks(folder):
    folder = Path(folder)
    if not folder.is_dir():
        return []
    return sorted(p for p in folder.iterdir()
                  if p.is_file() and p.suffix.lower() in CODEBOOK_SUFFIXES
                  and not p.name.startswith(("~$", ".")))


def codebook_text(path):
    path = Path(path)
    if path.suffix.lower() == ".docx":
        import docx  # python-docx, already pinned
        d = docx.Document(str(path))
        parts = [p.text for p in d.paragraphs]
        for t in d.tables:
            for row in t.rows:
                parts.append(" | ".join(c.text for c in row.cells))
        return "\n".join(parts)
    raw = path.read_bytes()
    for enc in ("utf-8-sig", "cp1252"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    return raw.decode("utf-8", errors="replace")


def _num(s):
    f = float(s)
    return int(f) if f.is_integer() else f


def parse_codebook(text):
    """Return {variable: {code: label}}."""
    book = {}
    for var, body in _ENTRY.findall(text):
        codes = {}
        for part in re.split(r"[,，;；]", body):
            m = _PAIR.match(part)
            if m:
                codes[_num(m.group(1))] = m.group(2)
        if codes:
            var = var.replace("+", "_")
            book.setdefault(var, {}).update(codes)
    return book


def lookup(book, column):
    if column in book:
        return book[column]
    if _WK.match(column):
        stem = _WK.sub("", column)
        for var, codes in book.items():
            if _WK.match(var) and _WK.sub("", var) == stem:
                return codes
    return None


def learn_labels(df):
    """{label: code} from every 'label (n)' cell in the table; ambiguous labels dropped."""
    seen = {}
    for col in df.columns:
        for v in df[col].dropna():
            if isinstance(v, str):
                m = _LABEL_CODE.match(v)
                if m:
                    seen.setdefault(m.group(1).strip(), set()).add(_num(m.group(2)))
    return {k: next(iter(c)) for k, c in seen.items() if len(c) == 1}


class _NotCode(Exception):
    pass


def code_column(series, bare=None):
    """Return (series, converted, odd, codes). odd = numbers outside the column's
    label codes, counted only when the labels give at least two codes."""
    import pandas as pd
    bare = bare or {}
    vals = series.dropna()
    texts = [v for v in vals if isinstance(v, str)]
    matches = [m for m in (_LABEL_CODE.match(v) for v in texts) if m]
    if not matches:
        return series, False, 0, set()
    codes = {_num(m.group(2)) for m in matches}

    def conv(v):
        if isinstance(v, str):
            m = _LABEL_CODE.match(v)
            if m:
                return _num(m.group(2))
            s = v.strip()
            if s in bare:
                return bare[s]
            if _PLAIN_NUM.match(s):
                return _num(s)
            raise _NotCode
        if isinstance(v, bool) or not isinstance(v, numbers.Number):
            raise _NotCode
        return v

    try:
        new_vals = [conv(v) for v in vals]
    except _NotCode:
        return series, False, 0, set()
    odd = sum(1 for v in new_vals if v not in codes) if len(codes) >= 2 else 0
    return series.map(lambda v: v if pd.isna(v) else conv(v)), True, odd, codes


def label_code_to_number(series, bare=None):
    new, done, _, _ = code_column(series, bare)
    return new, done


def apply_coding(df, book, changes=None):
    """Return (df, notes). With a changes list, numbers outside a column's label
    codes are set to missing and recorded; otherwise they are only flagged."""
    from . import clean
    notes = []
    converted, coded, off, odd_cols = [], [], [], []
    df = df.copy()
    bare = learn_labels(df)
    for col in df.columns:
        new, done, odd, codes = code_column(df[col], bare)
        if done:
            df[col] = new
            converted.append(str(col))
            if odd:
                odd_cols.append(f"{col} ({odd})")
                if changes is not None:
                    for i, v in df[col].items():
                        if v is not None and v == v and v not in codes:
                            changes.append({"column": str(col), "row": clean.row_id(df, i), "old": v,
                                            "new": "", "rule": "number outside the column's codes -> missing"})
                            df.at[i, col] = None
        codes_book = lookup(book, str(col)) if book else None
        if codes_book:
            coded.append(str(col))
            bad = 0
            for v in df[col].dropna():
                try:
                    if _num(v) not in codes_book:
                        bad += 1
                except (TypeError, ValueError):
                    bad += 1
            if bad:
                off.append(f"{col} ({bad})")
    if converted:
        notes.append(f"[CODING] 'label (n)' text -> number in {len(converted)} column(s): "
                     + ", ".join(converted[:15]) + (" ..." if len(converted) > 15 else ""))
    if odd_cols:
        what = "set to missing" if changes is not None else "check in Excel"
        notes.append(f"[CODING] numbers outside the column's label codes (count) - {what}: "
                     + ", ".join(odd_cols))
    if book:
        notes.append(f"[CODING] codebook covers {len(coded)} of {len(df.columns)} column(s)")
        if off:
            notes.append("[CODING] values not in the codebook (count): " + ", ".join(off[:15])
                         + (" ..." if len(off) > 15 else ""))
    return df, notes


def apply_folder_codebooks(df, folder, say=print, source=None):
    """Clean, apply codebooks, print counts; write cleaned copy + change list
    when source is given. Never raises."""
    try:
        import pandas as pd
        from . import clean
        if not isinstance(df, pd.DataFrame):
            say("[CODING] skipped: table is not a DataFrame")
            return df
        df, changes = clean.normalize(df)
        book = {}
        for p in find_codebooks(folder):
            try:
                found = parse_codebook(codebook_text(p))
            except Exception as exc:  # unreadable codebook: name it, carry on
                say(f"[CODING] cannot read {p.name}: {type(exc).__name__}")
                continue
            say(f"[CODING] {p.name}: {len(found)} coded variable(s)")
            book.update(found)
        df, notes = apply_coding(df, book, changes)
        df, n_num = clean.to_numbers(df)
        from . import scores
        try:
            df, score_notes = scores.add_scores(df)
        except Exception as exc:
            score_notes = [f"[SCORE] skipped: {type(exc).__name__}: {exc}"]
        notes = notes + score_notes
        for n in notes:
            say(n)
        if changes:
            by_rule = Counter(c["rule"] for c in changes)
            say(f"[CLEAN] {len(changes)} cell(s) changed: "
                + "; ".join(f"{r} ({k})" for r, k in by_rule.items()))
        if n_num:
            say(f"[CLEAN] number text -> numbers in {n_num} column(s)")
        if source is not None and (changes or n_num):
            try:
                xlsx, log = clean.write_outputs(df, changes, source)
                say(f"[CLEAN] cleaned copy: {xlsx}")
                say(f"[CLEAN] change list: {log}")
                say("[CLEAN] your original file was not changed")
            except Exception as exc:
                say(f"[CLEAN] could not write the cleaned copy: {type(exc).__name__}")
        return df
    except Exception as exc:
        say(f"[CODING] skipped: {type(exc).__name__}: {exc}")
        return df
