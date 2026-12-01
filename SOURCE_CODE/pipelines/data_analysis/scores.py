"""Derived scores for the trial layout used by the ankle study.

Added per visit (wk0, wk16, ...) when the item columns exist:
- wkN_CAIT_total: sum of CAIT items 1-9 (0-30); missing if any item is blank
  or out of range (item maxima 5,4,3,3,2,3,4,3,3).
- wkN_FAAM_ADL_pct / wkN_FAAM_Sport_pct: sum / (answered x 4) x 100 for items
  1-21 / 22-28; needs at least 19 / 6 answered; items outside 0-4 -> missing.
- wkN_SEBT_<direction>_pctLL: mean of the available trials / leg length x 100
  for the affected leg (wk0_CAIT0: 1 = left, 0 = right; falls back to the
  visit's CAIT0), and wkN_SEBT_composite_pctLL = mean of the 3 directions.
Counts only are reported; no cell value is printed.
"""
import re

CAIT_MAX = [5, 4, 3, 3, 2, 3, 4, 3, 3]
DIRS = ("Anterior", "Posteromedial", "Posterolateral")
FAAM_PARTS = (("ADL", range(1, 22), 19), ("Sport", range(22, 29), 6))
LEG = {"R": "Right_Leg_Length_wk0", "L": "Left_Leg_Length_wk0"}


def visits(df):
    found = set()
    for c in df.columns:
        m = re.match(r"^(wk\d+)_(?:CAIT1|FAAM1)$", str(c)) or re.match(r"^[RL]Anterior1_(wk\d+)$", str(c))
        if m:
            found.add(m.group(1))
    return sorted(found, key=lambda w: int(w[2:]))


def _n(df, col):
    import pandas as pd
    return pd.to_numeric(df[col], errors="coerce")


def add_scores(df):
    """Return (df, notes)."""
    import pandas as pd
    notes, new = [], {}
    wks = visits(df)
    for wk in wks:
        items = [f"{wk}_CAIT{i}" for i in range(1, 10)]
        if all(c in df.columns for c in items):
            block = pd.concat([_n(df, c) for c in items], axis=1)
            maxes = pd.Series(CAIT_MAX, index=block.columns)
            bad = ((block < 0) | block.gt(maxes, axis="columns")).any(axis=1)
            new[f"{wk}_CAIT_total"] = block.sum(axis=1, min_count=9).mask(bad)
            if int(bad.sum()):
                notes.append(f"[SCORE] {wk}_CAIT_total: {int(bad.sum())} row(s) with an item out of range -> missing")
        for label, rng, need in FAAM_PARTS:
            cols = [f"{wk}_FAAM{i}" for i in rng]
            if all(c in df.columns for c in cols):
                block = pd.concat([_n(df, c) for c in cols], axis=1)
                bad = ((block < 0) | (block > 4)).any(axis=1)
                answered = block.notna().sum(axis=1)
                pct = block.sum(axis=1) / (answered * 4) * 100
                new[f"{wk}_FAAM_{label}_pct"] = pct.mask((answered < need) | bad)
                if int(bad.sum()):
                    notes.append(f"[SCORE] {wk}_FAAM_{label}_pct: {int(bad.sum())} row(s) with an item outside 0-4 -> missing")
    if "wk0_CAIT0" in df.columns and all(c in df.columns for c in LEG.values()):
        side0 = _n(df, "wk0_CAIT0")
        short = 0
        for wk in wks:
            side = side0.fillna(_n(df, f"{wk}_CAIT0")) if f"{wk}_CAIT0" in df.columns else side0
            per_dir = []
            for d in DIRS:
                cols = {s: [f"{s}{d}{t}_{wk}" for t in (1, 2, 3)] for s in "RL"}
                if not all(c in df.columns for s in "RL" for c in cols[s]):
                    per_dir = []
                    break
                pct = {}
                for s in "RL":
                    block = pd.concat([_n(df, c) for c in cols[s]], axis=1)
                    k = block.notna().sum(axis=1)
                    short += int(((k > 0) & (k < 3)).sum())
                    pct[s] = block.mean(axis=1) / _n(df, LEG[s]) * 100
                aff = pct["L"].where(side == 1, pct["R"].where(side == 0))
                new[f"{wk}_SEBT_{d}_pctLL"] = aff
                per_dir.append(aff)
            if per_dir:
                new[f"{wk}_SEBT_composite_pctLL"] = pd.concat(per_dir, axis=1).mean(axis=1, skipna=False)
        no_side = int((~side0.isin([0, 1])).sum())
        if no_side:
            notes.append(f"[SCORE] SEBT: {no_side} row(s) without a 0/1 side in wk0_CAIT0 (visit CAIT0 used if present)")
        if short:
            notes.append(f"[SCORE] SEBT: {short} leg-direction mean(s) used fewer than 3 trials")
    if new:
        df = df.drop(columns=[c for c in new if c in df.columns])
        df = pd.concat([df, pd.DataFrame(new, index=df.index)], axis=1).copy()
        notes.insert(0, f"[SCORE] added {len(new)} column(s) at the end of the table: CAIT total, "
                        "FAAM ADL/Sport %, SEBT % leg length (affected side: wk0_CAIT0 1 = left, 0 = right)")
    if "BW" in df.columns and "BH" in df.columns:
        notes.append("[SCORE] note: the codebook labels BW as height (身高) and BH as weight (體重)")
    return df, notes
