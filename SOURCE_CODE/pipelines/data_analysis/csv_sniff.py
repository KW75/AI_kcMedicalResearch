"""Read ;-, tab- or |-separated CSV files; strip spaces around column names (Session 53, PR #178).

table.py keeps calling pd.read_csv as before. This proxy only adds sep=... when the header
line clearly uses another separator than a comma, and strips spaces around column names.
Only the header line is looked at; cell values are never printed.
"""
from __future__ import annotations

from pathlib import Path

STRIP_ALL = True
SAY = True
CANDIDATES = (";", "\t", "|")
NAMES = {";": "';'", "\t": "tab", "|": "'|'"}


def _say(msg):
    if SAY:
        print(msg)


def _head(src, n=65536):
    if isinstance(src, (str, Path)):
        p = Path(str(src))
        if not p.is_file():
            return None
        with open(p, "rb") as fh:
            return fh.read(n)
    if hasattr(src, "read") and hasattr(src, "seek") and hasattr(src, "tell"):
        try:
            pos = src.tell()
            data = src.read(n)
            src.seek(pos)
            return data
        except Exception:
            return None
    return None


def sniff(src):
    """';', '\\t' or '|' when the header line uses it more than commas, else None."""
    data = _head(src)
    if not data:
        return None
    if isinstance(data, bytes):
        data = data.decode("utf-8-sig", errors="replace")
    lines = data.lstrip("\ufeff").splitlines()
    first = lines[0] if lines else ""
    best, n = None, first.count(",")
    for c in CANDIDATES:
        k = first.count(c)
        if k > n:
            best, n = c, k
    return best


def strip_cols(df, sniffed=False):
    if not (STRIP_ALL or sniffed):
        return df
    cols = list(df.columns)
    new = [c.strip() if isinstance(c, str) else c for c in cols]
    if new != cols and len(set(new)) == len(new):
        df.columns = new
        _say(f"[CSV] spaces around {sum(a != b for a, b in zip(cols, new))} column name(s) removed")
    return df


class PandasProxy:
    _csv_sniff = True

    def __init__(self, pd):
        object.__setattr__(self, "_pd", pd)

    def __getattr__(self, name):
        return getattr(object.__getattribute__(self, "_pd"), name)

    def read_csv(self, src, *args, **kwargs):
        sep = None
        if not args and "sep" not in kwargs and "delimiter" not in kwargs:
            sep = sniff(src)
            if sep:
                kwargs["sep"] = sep
                kwargs.setdefault("skipinitialspace", True)
                _say(f"[CSV] values separated by {NAMES[sep]} (not commas) - read with that separator")
        df = self._pd.read_csv(src, *args, **kwargs)
        if isinstance(df, self._pd.DataFrame):
            df = strip_cols(df, bool(sep))
        return df


def proxy(pd):
    return pd if getattr(pd, "_csv_sniff", False) else PandasProxy(pd)
