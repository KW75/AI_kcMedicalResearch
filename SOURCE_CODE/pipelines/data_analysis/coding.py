"""Data coding (codebook) intake for data_analysis.

Reads a codebook (.docx/.md/.txt) next to the data file and applies it.
Pattern in the codebook: (var; 1=label, 0=label) in half- or full-width
brackets. A wk0_ entry also applies to every other wkN_ prefix.
Separately, text cells 'label (n)' (e.g. '有 (1)') become the number n.
No cell value is ever printed: only column names and counts.
"""
import re
from pathlib import Path

CODEBOOK_SUFFIXES = (".docx", ".md", ".txt")
_ENTRY = re.compile(r"[(（]\s*([A-Za-z][\w+]*)\s*[;；]\s*([^()（）]*?=[^()（）]*)[)）]")
_PAIR = re.compile(r"^\s*(-?\d+(?:\.\d+)?)\s*=\s*(.+?)\s*$")
_LABEL_CODE = re.compile(r"^\s*.*?[(（]\s*(-?\d+(?:\.\d+)?)\s*[)）]\s*$")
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


_PLAIN_NUM = re.compile(r"^\s*-?\d+(?:\.\d+)?\s*$")


def label_code_to_number(series):
    """'有 (1)' -> 1. Mixed columns (label text + plain numbers) are converted
    too; a column with any other text is left unchanged."""
    import numbers
    vals = series.dropna()
    texts = [v for v in vals if isinstance(v, str)]
    if not texts or not any(_LABEL_CODE.match(v) for v in texts):
        return series, False
    for v in vals:
        if isinstance(v, str):
            if not (_LABEL_CODE.match(v) or _PLAIN_NUM.match(v)):
                return series, False
        elif isinstance(v, bool) or not isinstance(v, numbers.Number):
            return series, False

    def conv(v):
        if isinstance(v, str):
            m = _LABEL_CODE.match(v)
            return _num(m.group(1)) if m else _num(v)
        return v
    return series.map(conv), True


def apply_coding(df, book):
    """Return (df, notes). Notes are names and counts only."""
    notes = []
    converted, coded, off = [], [], []
    df = df.copy()
    for col in df.columns:
        new, done = label_code_to_number(df[col])
        if done:
            df[col] = new
            converted.append(str(col))
        codes = lookup(book, str(col)) if book else None
        if codes:
            coded.append(str(col))
            vals = df[col].dropna()
            bad = 0
            for v in vals:
                try:
                    if _num(v) not in codes:
                        bad += 1
                except (TypeError, ValueError):
                    bad += 1
            if bad:
                off.append(f"{col} ({bad})")
    if converted:
        notes.append(f"[CODING] 'label (n)' text -> number in {len(converted)} column(s): "
                     + ", ".join(converted[:15]) + (" ..." if len(converted) > 15 else ""))
    if book:
        notes.append(f"[CODING] codebook covers {len(coded)} of {len(df.columns)} column(s)")
        if off:
            notes.append("[CODING] values not in the codebook (count): " + ", ".join(off[:15])
                         + (" ..." if len(off) > 15 else ""))
    return df, notes


def apply_folder_codebooks(df, folder, say=print):
    """Find codebooks in folder, apply them, print notes; never raises."""
    try:
        import pandas as pd
        if not isinstance(df, pd.DataFrame):
            say("[CODING] skipped: table is not a DataFrame")
            return df
        book = {}
        for p in find_codebooks(folder):
            try:
                found = parse_codebook(codebook_text(p))
            except Exception as exc:  # unreadable codebook: name it, carry on
                say(f"[CODING] cannot read {p.name}: {type(exc).__name__}")
                continue
            say(f"[CODING] {p.name}: {len(found)} coded variable(s)")
            book.update(found)
        df, notes = apply_coding(df, book)
        for n in notes:
            say(n)
        return df
    except Exception as exc:
        say(f"[CODING] skipped: {type(exc).__name__}: {exc}")
        return df
