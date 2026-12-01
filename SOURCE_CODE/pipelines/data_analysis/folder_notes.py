"""What the non-table files in the input folder are for (Session 53, PR #172).

Only file names are looked at (pairs.find_pairs also only lists names); no file is opened.
"""
from __future__ import annotations

from pathlib import Path

STUDY_SUFFIX = ".study.json"
RANGES_SUFFIX = ".ranges.json"


def describe(folder, usable, skipped):
    """(lines for files used automatically, names that are really not read)."""
    usable = [str(u) for u in usable]
    skipped = [str(s) for s in skipped]
    usable_low = {u.lower() for u in usable}
    used, other, done = [], [], set()
    try:
        from . import pairs
        found, suffix = pairs.find_pairs(Path(folder)), pairs.SUFFIX
    except Exception:
        found, suffix = [], ""
    for data, names, stem in found:
        if data.name in skipped and names.name in skipped:
            out = stem + suffix
            what = f"combined into {out}" if out.lower() in usable_low else "data + description (not combined)"
            used.append((f"{data.name} + {names.name}", what))
            done |= {data.name, names.name}
    for name in skipped:
        if name in done:
            continue
        low = name.lower()
        if low.endswith(STUDY_SUFFIX):
            stem = name[: -len(STUDY_SUFFIX)].lower()
            data = next((u for u in usable if Path(u).stem.lower() == stem), None)
            used.append((name, f"settings for {data}" if data else "settings (its data file is not in the folder)"))
        elif low.endswith(RANGES_SUFFIX):
            stem = name[: -len(RANGES_SUFFIX)].lower()
            data = next((u for u in usable if Path(u).stem.lower() == stem), None)
            used.append((name, f"plausible ranges for {data}" if data else "plausible ranges (its data file is not in the folder)"))
        elif low.endswith(".docx"):
            used.append((name, "codebook (read when a table is loaded)"))
        else:
            other.append(name)
    width = max((len(a) for a, _ in used), default=0)
    return [f"{a.ljust(width)}  {b}" for a, b in used], other
