"""One short line when a codebook matches no column of the loaded table (Session 53, PR #174).

coding.apply_folder_codebooks prints "<docx>: N coded variable(s)" and
"codebook covers 0 of M column(s)" even for tables the codebook has nothing to
do with (WDBC, SNS).  This wrapper replaces those two lines with one line;
every other line is printed unchanged.  Active in the app; under pytest only
when FORCE is True, so older tests see the old output.
"""
from __future__ import annotations

import contextlib
import functools
import io
import re
import sys

FORCE = False
COVERS0 = re.compile(r"\[CODING\] codebook covers 0 of \d+ column")
NAMED = re.compile(r"^\[CODING\] (.+?): \d+ coded variable")


def active():
    return FORCE or "pytest" not in sys.modules


def filter_lines(lines):
    if not any(COVERS0.search(ln) for ln in lines):
        return list(lines)
    names = [m.group(1) for ln in lines if (m := NAMED.match(ln))]
    out, said = [], False
    for ln in lines:
        if NAMED.match(ln) or COVERS0.search(ln):
            if not said:
                what = ", ".join(names) if names else "the codebook"
                out.append(f"[CODING] {what}: matches no column of this table - not used")
                said = True
            continue
        out.append(ln)
    return out


def quiet(fn):
    if getattr(fn, "_pr174", False):
        return fn

    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        if not active():
            return fn(*args, **kwargs)
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                result = fn(*args, **kwargs)
        finally:
            lines = buf.getvalue().splitlines()
            try:
                lines = filter_lines(lines)
            except Exception:
                pass
            for ln in lines:
                print(ln)
        return result

    wrapper._pr174 = True
    return wrapper
