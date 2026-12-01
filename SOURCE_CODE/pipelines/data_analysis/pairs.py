"""Data file + description file pairs for the data_analysis pipeline (Session 53, PR #169).

Some data sets come as two files: a table without a header row (for example
wdbc.data) and a text file that describes the columns (wdbc.names).  When both
are in the input folder, prepare_folder() reads the table with the column names
and value codes from the description and writes <name>_with_names.csv next to
them, so the normal file list offers it.  The two original files are never
changed.  Plain Python on this machine; nothing is sent anywhere.
"""
from __future__ import annotations

import re
from pathlib import Path

import pandas as pd

DATA_EXT = (".data", ".dat", ".txt")
SUFFIX = "_with_names.csv"
ID_RE = re.compile(r"^(id|id_?no|id_number|.*_id)$", re.I)


def _snake(text):
    head = text.split("(")[0]
    s = re.sub(r"\W+", "_", head.strip()).strip("_").lower()
    return s or "col"


def _codes(text):
    m = re.search(r"\(([^()]*=[^()]*)\)", text)
    if not m:
        return {}
    found = re.findall(r"([^\s,;=]+)\s*=\s*([^,;]+)", m.group(1))
    if len(found) < 2:
        return {}
    out = {}
    for k, v in found:
        v = v.strip()
        out[k.strip()] = v[:1].upper() + v[1:]
    return out


def _key(v):
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v).strip()


def _section(text):
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if re.search(r"(?i)attribute\s+information", line):
            start = i + 1
            break
    if start is None:
        return lines
    out = []
    for line in lines[start:]:
        if re.match(r"^\d+\.\s+\S", line):
            break
        out.append(line)
    return out


def parse_names(text, ncols):
    """(column names, value codes per column, how many columns the text named)."""
    sec = _section(text)
    body = "\n".join(sec).lower()
    single, ranges, letters = {}, [], []
    for line in sec:
        m = re.match(r"^\s*(\d+)\s*-\s*(\d+)\s*[.)]\s*(.*)$", line)
        if m:
            ranges.append((int(m.group(1)), int(m.group(2))))
            continue
        m = re.match(r"^\s*(\d+)[.)]\s+(.+?)\s*$", line)
        if m:
            single[int(m.group(1))] = m.group(2)
            continue
        m = re.match(r"^\s*[a-z]\)\s+(.+?)\s*$", line)
        if m:
            letters.append(_snake(m.group(1)))
    names, codes = {}, {}
    for pos, txt in single.items():
        names[pos] = _snake(txt)
        c = _codes(txt)
        if c:
            codes[names[pos]] = c
    for lo, hi in ranges:
        n, k = hi - lo + 1, len(letters)
        if k and n % k == 0:
            m = n // k
            if m == 3 and all(w in body for w in ("mean", "standard error", "worst")):
                sufs = ["mean", "se", "worst"]
            elif m == 1:
                sufs = [""]
            else:
                sufs = [str(i + 1) for i in range(m)]
            block = [f"{f}_{s}" if s else f for s in sufs for f in letters]
        else:
            block = [f"col{p}" for p in range(lo, hi + 1)]
        for p, nm in zip(range(lo, hi + 1), block):
            names[p] = nm
    cols, seen = [], {}
    for p in range(1, ncols + 1):
        nm = names.get(p, f"col{p}")
        if nm in seen:
            seen[nm] += 1
            nm = f"{nm}_{seen[nm]}"
        else:
            seen[nm] = 1
        cols.append(nm)
    return cols, codes, len(names)


def _sep(line):
    if "," in line:
        return ","
    if "\t" in line:
        return "\t"
    return r"\s+"


def _is_number(tok):
    try:
        float(tok)
        return True
    except ValueError:
        return False


def read_pair(data_path, names_path):
    """The table with names and codes from the description, plus notes for the screen."""
    data_path, names_path = Path(data_path), Path(names_path)
    raw = data_path.read_text(encoding="utf-8", errors="replace")
    first = next((ln for ln in raw.splitlines() if ln.strip()), "")
    if not first:
        raise ValueError(f"{data_path.name} is empty")
    sep = _sep(first)
    toks = [t.strip() for t in re.split(sep, first.strip())]
    header = sum(_is_number(t) for t in toks) < len(toks) / 2
    kw = {"skipinitialspace": True} if sep == "," else {}
    df = pd.read_csv(data_path, sep=sep, header=0 if header else None, na_values=["?"],
                     encoding="utf-8", encoding_errors="replace", **kw)
    text = names_path.read_text(encoding="utf-8", errors="replace")
    cols, codes, found = parse_names(text, df.shape[1])
    notes = []
    if header:
        notes.append(f"first row of {data_path.name} used as column names")
        codes = {c: v for c, v in codes.items() if c in df.columns}
    else:
        df.columns = cols
        if found == 0:
            notes.append(f"no column list found in {names_path.name}: columns named col1, col2, ...")
        elif found != df.shape[1]:
            notes.append(f"{names_path.name} names {found} column(s), the table has {df.shape[1]} - check the names")
    for c in df.columns:
        if not pd.api.types.is_numeric_dtype(df[c]):
            df[c] = df[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    for c, mp in codes.items():
        keys = df[c].dropna().map(_key)
        if len(keys) and set(keys) <= set(mp):
            df[c] = df[c].map(lambda v: mp.get(_key(v), v) if pd.notna(v) else v)
            notes.append(f"codes in {c}: " + ", ".join(f"{k} = {v}" for k, v in mp.items()))
    for c in list(df.columns):
        if ID_RE.match(str(c)) and len(df) > 1 and df[c].notna().all() and df[c].is_unique:
            df = df.drop(columns=c)
            notes.append(f"left out {c}: a different value in every row (an ID, not a measurement)")
    return df, notes


def find_pairs(folder):
    folder = Path(folder)
    files = {p.name.lower(): p for p in folder.iterdir()
             if p.is_file() and not p.name.startswith((".", "~$"))}
    out = {}
    for low, p in sorted(files.items()):
        if low.endswith(".names") or low.endswith(".names.txt"):
            continue
        if low.endswith(".data.txt"):
            stem = p.name[:-9]
        elif p.suffix.lower() in DATA_EXT:
            stem = p.name[: -len(p.suffix)]
        else:
            continue
        for cand in (stem + ".names", stem + ".names.txt"):
            if cand.lower() in files and stem.lower() not in out:
                out[stem.lower()] = (p, files[cand.lower()], stem)
                break
    return list(out.values())


def prepare_folder(folder, echo=print):
    """Write <name>_with_names.csv for every data + description pair; return the screen lines."""
    msgs = []
    try:
        folder = Path(folder)
        if not folder.is_dir():
            return msgs
        found = find_pairs(folder)
    except Exception:
        return msgs
    for data, names, stem in found:
        out = folder / (stem + SUFFIX)
        label = f"{data.name} + {names.name}"
        try:
            newest = max(data.stat().st_mtime, names.stat().st_mtime)
            if out.exists() and out.stat().st_mtime >= newest:
                msgs.append(f"[PAIR] {out.name} is up to date (from {label})")
                continue
            df, notes = read_pair(data, names)
            df.to_csv(out, index=False, encoding="utf-8-sig")
            msgs.append(f"[PAIR] {label} -> {out.name} ({len(df)} rows, {df.shape[1]} columns)")
            msgs.extend(f"[PAIR] {n}" for n in notes)
            msgs.append(f"[PAIR] your original files were not changed; choose {out.name} in the file list")
        except Exception as e:
            msgs.append(f"[PAIR] {label} not converted: {e}")
    for m in msgs:
        echo(m)
    return msgs
