"""Participant flow (CONSORT), blinding check and per-protocol sensitivity for Trial tables (PR #168).

Counts only; no cell value is printed. Settings come from the study settings file:
  "withdraw":       {"column", "value", "confirmed"}
  "blinding_guess": {"column", "confirmed"}  (patient's guess of their arm, coded like the group column)
  "per_protocol":   {"enabled", "exclude_column", "exclude_value"}  (off by default)
"""
from __future__ import annotations

import numpy as np

from .study import code

BANG_NOTE = ("  Bang index: 0 = consistent with random guessing, 1 = all guessed their own arm, "
             "-1 = all guessed the other arm; 95% CI approximate.")


def _col(df, name):
    cols = [str(c) for c in df.columns]
    if name is None or str(name) not in cols:
        return None
    return df.iloc[:, cols.index(str(name))]


def flow_tables(df, codes, a1, a0, fups, outcomes, lab, cfg):
    """(flow_rows, blinding_rows, lines). Never raises."""
    try:
        return _tables(df, codes, a1, a0, fups, outcomes, lab, cfg or {})
    except Exception as e:
        return [], [], [f"Participant flow / blinding check: not made ({e})"]


def _tables(df, codes, a1, a0, fups, outcomes, lab, cfg):
    arms = [a1, a0]
    cv = np.array(list(codes), dtype=object)
    m = {k: np.asarray(cv == k, dtype=bool) for k in arms}
    rows = []

    def add(step, vals):
        r = {"Step": step}
        for k in arms:
            r[lab[k]] = int(vals[k])
        r["Total"] = int(sum(int(vals[k]) for k in arms))
        rows.append(r)

    add("Randomised", {k: m[k].sum() for k in arms})
    wd = cfg.get("withdraw") or {}
    ws = _col(df, wd.get("column"))
    wmask = None
    if ws is not None:
        wv = code(wd.get("value"))
        wmask = np.asarray((ws.map(code) == wv).values, dtype=bool)
        tag = "" if wd.get("confirmed") else ", assumed"
        add(f"Withdrew ({wd['column']} = {wv}{tag})", {k: (m[k] & wmask).sum() for k in arms})
    cols = {str(c) for c in df.columns}
    seen_any = np.zeros(len(df), dtype=bool)
    for v in fups or []:
        names = [f"{v}_{o.get('suffix')}" for o in outcomes or [] if f"{v}_{o.get('suffix')}" in cols]
        if not names:
            continue
        seen = np.column_stack([_col(df, n).notna().values for n in names]).any(axis=1)
        seen_any |= seen
        add(f"Seen at {v} (any outcome recorded)", {k: (m[k] & seen).sum() for k in arms})
    if wmask is not None:
        add("Withdrew but has some follow-up data", {k: (m[k] & wmask & seen_any).sum() for k in arms})
    lines = [f"Participant flow (CONSORT; {lab[a1]} / {lab[a0]} / total):"]
    lines += [f"  {r['Step']}: {r[lab[a1]]} / {r[lab[a0]]} / {r['Total']}" for r in rows]

    brows = []
    bg = cfg.get("blinding_guess") or {}
    gs = _col(df, bg.get("column"))
    if gs is not None:
        gc = np.array(list(gs.map(code)), dtype=object)
        answered = np.array([x is not None for x in gc], dtype=bool)
        tag = "" if bg.get("confirmed") else ", assumed"
        lines.append(f"Blinding check ({bg['column']} = patient's guess of their arm{tag}):")
        for k in arms:
            other = a0 if k == a1 else a1
            mk = m[k]
            n = int((mk & answered).sum())
            correct = int((mk & np.asarray(gc == k, dtype=bool)).sum())
            wrong = int((mk & np.asarray(gc == other, dtype=bool)).sum())
            known = correct + wrong
            dk = n - known
            if known:
                p = correct / known
                bi = (2 * p - 1) * known / n
                se = 2 * np.sqrt(p * (1 - p) / known) * known / n
                bi_txt = f"{bi:.2f} ({bi - 1.96 * se:.2f} to {bi + 1.96 * se:.2f})"
                pct = f"{100 * correct / known:.0f}%"
            else:
                bi_txt, pct = "-", "-"
            brows.append({"Arm": lab[k], "Answered": n, "Guessed own arm": correct, "Guessed other arm": wrong,
                          "Other answer": dk, "No answer": int(mk.sum()) - n, "Own arm %": pct,
                          "Bang blinding index (95% CI)": bi_txt})
            lines.append(f"  {lab[k]}: {correct} of {known} guessed their own arm ({pct}); Bang index {bi_txt}"
                         + (f"; {dk} other answer(s)" if dk else ""))
        lines.append(BANG_NOTE)
    return rows, brows, lines


def per_protocol(df, group, cfg, run):
    """Per-protocol sensitivity lines ([] when off). Never raises."""
    pp = (cfg or {}).get("per_protocol") or {}
    if not pp.get("enabled"):
        return []
    col = pp.get("exclude_column")
    s = _col(df, col)
    if s is None:
        return [f"Per-protocol sensitivity: not run (column '{col}' not in the data)"]
    val = code(pp.get("exclude_value"))
    drop = np.asarray((s.map(code) == val).values, dtype=bool)
    try:
        res = run(df[~drop].reset_index(drop=True), group, out_dir=None, cfg=dict(cfg, per_protocol=None))
    except Exception as e:
        return [f"Per-protocol sensitivity: not run ({e})"]
    head = (f"Per-protocol sensitivity (excluding {col} = {val}: {int(drop.sum())} patient(s)); "
            "ANCOVA p < 0.05, not adjusted:")
    return [head] + (["  " + r["Result"] for r in (res.get("table3") or [])] or ["  none"])


def md_lines(flow_rows, blind_rows, notes):
    out = []
    for title, rows in (("Participant flow (CONSORT)", flow_rows), ("Blinding check", blind_rows)):
        if rows:
            keys = list(rows[0])
            out += [f"## {title}", "", "| " + " | ".join(keys) + " |", "|" + "---|" * len(keys)]
            out += ["| " + " | ".join(str(r.get(k, "")) for k in keys) + " |" for r in rows]
            out.append("")
    extra = [l.strip() for l in notes or [] if l.startswith(("Per-protocol", "  Bang", "Participant flow / "))]
    if extra:
        out += ["### Notes", ""] + extra + [""]
    return out
