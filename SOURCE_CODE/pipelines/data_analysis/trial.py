"""Two-arm trial tables (menu 5), driven by study settings (study.py). PR #165, made generic in PR #166.

Table 1: baseline by arm (mean SD / n %, SMD, no p).
Table 2: each outcome x follow-up: Welch raw and change differences, ANCOVA
         (follow-up ~ group + baseline) with 95% CI, p, Cohen's d.
Table 3: ANCOVA p < ALPHA, NOT adjusted for multiple comparisons.
Differences = first arm in the settings minus second arm. No cell value is printed.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from . import study
from .compare import CompareError
from . import mixed
from . import flow

ALPHA = 0.05
KNOWN_ARMS = {"Group_random_wk52": {"1": "Prolotherapy, assumed", "0": "Control, assumed"}}
ECHO = False


class TrialError(CompareError):
    """Trial tables cannot be made (kept from PR #165)."""


def welch(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if len(a) < 2 or len(b) < 2:
        return None
    d = a.mean() - b.mean()
    va, vb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)
    se = np.sqrt(va + vb)
    if se == 0:
        return None
    df = (va + vb) ** 2 / (va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1))
    t = stats.t.ppf(0.975, df)
    return d, d - t * se, d + t * se, float(2 * stats.t.sf(abs(d / se), df))


def ancova(y, g, x):
    y, g, x = (np.asarray(v, float) for v in (y, g, x))
    n = len(y)
    if n < 5:
        return None
    X = np.column_stack([np.ones(n), g, x])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    dof = n - 3
    s2 = resid @ resid / dof
    try:
        cov = s2 * np.linalg.inv(X.T @ X)
    except np.linalg.LinAlgError:
        return None
    se = np.sqrt(cov[1, 1])
    if not se > 0:
        return None
    t = stats.t.ppf(0.975, dof)
    b = beta[1]
    return b, b - t * se, b + t * se, float(2 * stats.t.sf(abs(b / se), dof)), n


def _num(s):
    return pd.to_numeric(s, errors="coerce")


def _f(v, d=2):
    return "-" if v is None or v != v else f"{v:.{d}f}"


def trial_tables(df, group, out_dir=None, cfg=None):
    cols = [str(c) for c in df.columns]
    if cfg is None:
        cur = study.current()
        if cur and (study._STATE.get("df") is df or cur.get("group") in cols):
            cfg = cur
    if cfg is None:
        cfg = study.check(df, study.detect(df))
    if isinstance(group, (int, np.integer)) and str(group) not in cols:
        group = cols[int(group)]
    group = str(group) if group is not None else cfg.get("group")
    if group not in cols:
        raise TrialError("group column not found")
    codes = df[group].map(study.code)
    levels = [k for k in sorted(set(codes.dropna()), key=study.sort_key, reverse=True)]
    if len(levels) != 2:
        raise TrialError(f"Trial tables need exactly 2 groups in {group} (found {len(levels)})")
    arms = cfg.get("arms") if cfg.get("group") == group else None
    arms = arms or KNOWN_ARMS.get(group) or {}
    order = [k for k in arms if k in levels] or levels
    order += [k for k in levels if k not in order]
    a1, a0 = order[0], order[1]
    lab = {k: f"Group {k} ({arms[k]})" if k in arms else f"Group {k}" for k in order}
    base, fups = cfg.get("baseline"), cfg.get("followups") or []
    outcomes = cfg.get("outcomes") or []
    if not base or not outcomes:
        raise TrialError("no baseline visit or outcomes in the study settings - open the .study.json file")
    m1, m0 = (codes == a1).values, (codes == a0).values

    t1 = []
    for b in cfg.get("baseline_variables") or []:
        c = b.get("column")
        if c not in cols:
            continue
        s = df[c]
        num = _num(s)
        row = {"Characteristic": b.get("label") or c}
        if num.notna().sum() >= 0.8 * max(1, s.notna().sum()) and num.nunique() > 2:
            x1, x0 = num[m1].dropna(), num[m0].dropna()
            for k, x in ((a1, x1), (a0, x0)):
                row[lab[k]] = f"{x.mean():.1f} ({x.std(ddof=1):.1f}) n={len(x)}" if len(x) else "-"
            sp = np.sqrt((x1.var(ddof=1) + x0.var(ddof=1)) / 2) if len(x1) > 1 and len(x0) > 1 else np.nan
            row["SMD"] = _f((x1.mean() - x0.mean()) / sp if sp and sp == sp else None)
            t1.append(row)
        else:
            vals = s.map(study.code)
            for v in sorted(set(vals.dropna()), key=study.sort_key)[:12]:
                r = {"Characteristic": f"{row['Characteristic']} = {v}"}
                ps = []
                for k, mk in ((a1, m1), (a0, m0)):
                    n = int(vals[mk].notna().sum())
                    c_ = int((vals[mk] == v).sum())
                    ps.append(c_ / n if n else np.nan)
                    r[lab[k]] = f"{c_} ({100 * c_ / n:.1f}%)" if n else "-"
                pp = (ps[0] + ps[1]) / 2
                r["SMD"] = _f((ps[0] - ps[1]) / np.sqrt(pp * (1 - pp)) if 0 < pp < 1 else None)
                t1.append(r)

    t2, sig, t3rows = [], [], []
    for o in outcomes:
        sfx, olab = o["suffix"], o.get("label") or o["suffix"]
        xb = f"{base}_{sfx}"
        if xb not in cols:
            continue
        for v in fups:
            yc = f"{v}_{sfx}"
            if yc not in cols:
                continue
            y, x = _num(df[yc]), _num(df[xb])
            raw = welch(y[m1].dropna(), y[m0].dropna())
            ch = y - x
            chg = welch(ch[m1].dropna(), ch[m0].dropna())
            ok = y.notna() & x.notna() & (m1 | m0)
            an = ancova(y[ok], m1[ok.values].astype(float), x[ok])
            y1, y0 = y[m1].dropna(), y[m0].dropna()
            sp = np.sqrt(((len(y1) - 1) * y1.var(ddof=1) + (len(y0) - 1) * y0.var(ddof=1)) /
                         (len(y1) + len(y0) - 2)) if len(y1) > 1 and len(y0) > 1 else np.nan
            d = an[0] / sp if an and sp and sp == sp else None
            t2.append({"Outcome": olab, "Visit": v, f"n {lab[a1]}": len(y1), f"n {lab[a0]}": len(y0),
                       f"Mean {lab[a1]}": _f(y1.mean() if len(y1) else None),
                       f"Mean {lab[a0]}": _f(y0.mean() if len(y0) else None),
                       "Raw diff (95% CI)": f"{_f(raw[0])} ({_f(raw[1])} to {_f(raw[2])})" if raw else "-",
                       "Raw p": _f(raw[3], 3) if raw else "-",
                       "Change diff (95% CI)": f"{_f(chg[0])} ({_f(chg[1])} to {_f(chg[2])})" if chg else "-",
                       "Change p": _f(chg[3], 3) if chg else "-",
                       "ANCOVA diff (95% CI)": f"{_f(an[0])} ({_f(an[1])} to {_f(an[2])})" if an else "-",
                       "ANCOVA p": _f(an[3], 3) if an else "-", "ANCOVA n": an[4] if an else 0,
                       "Cohen's d": _f(d)})
            if an and an[3] < ALPHA:
                sig.append(f"  {olab} {v}: {an[0]:.2f} ({an[1]:.2f} to {an[2]:.2f}) p {an[3]:.3f} "
                           f"(change p {_f(chg[3], 3) if chg else '-'}, raw p {_f(raw[3], 3) if raw else '-'}); "
                           f"higher in {lab[a1] if an[0] > 0 else lab[a0]}")
                t3rows.append(dict(t2[-1], Direction=f"higher in {lab[a1] if an[0] > 0 else lab[a0]}", Result=sig[-1].strip()))
    t4, t4lines = mixed.mixed_table(df, codes, a1, a0, base, fups, outcomes, lab)
    flow_rows, blind_rows, flow_lines = flow.flow_tables(df, codes, a1, a0, fups, outcomes, lab, cfg)
    pp_lines = flow.per_protocol(df, group, cfg, trial_tables)
    ntests = sum(1 for r in t2 if r["ANCOVA n"])
    note = (f"Differences = {lab[a1]} - {lab[a0]}. " +
            (cfg.get("arms_note") or "") +
            ("" if cfg.get("arms_confirmed") else " Arm labels not confirmed in the study settings; if reversed, every difference changes sign."))
    lines = [f"Trial tables: group {group}; baseline {base}; follow-ups {', '.join(fups)}",
             f"Table 1: {len(t1)} baseline row(s); Table 2: {len(t2)} row(s)",
             f"Table 3 (ANCOVA p < {ALPHA}; NOT adjusted for multiple comparisons, {ntests} tests):"]
    lines += sig or ["  none"]
    if not any(k in arms for k in order):
        lines.append(f"Group codes only: {group} has no arm labels; differences = {lab[a1]} - {lab[a0]}. "
                     "Add labels in the .study.json file.")
    lines += t4lines
    lines += flow_lines + pp_lines
    if out_dir:
        out = Path(out_dir)
        out.mkdir(parents=True, exist_ok=True)
        t3 = pd.DataFrame(t3rows)
        with pd.ExcelWriter(out / "trial_tables.xlsx") as w:
            pd.DataFrame(t1).to_excel(w, sheet_name="Table1_baseline", index=False)
            pd.DataFrame(t2).to_excel(w, sheet_name="Table2_outcomes", index=False)
            t3.to_excel(w, sheet_name="Table3_significant", index=False)
            pd.DataFrame(t4).to_excel(w, sheet_name="Table4_mixed_model", index=False)
            if flow_rows:
                pd.DataFrame(flow_rows).to_excel(w, sheet_name="Flow", index=False)
            if blind_rows:
                pd.DataFrame(blind_rows).to_excel(w, sheet_name="Blinding", index=False)
            pd.DataFrame({"Note": [note]}).to_excel(w, sheet_name="Notes", index=False)
        md = ["# Trial tables", "", note, ""]
        for title, t in (("Table 1. Baseline", t1), ("Table 2. Outcomes", t2)):
            md += [f"## {title}", ""]
            if t:
                keys = list(t[0])
                md += ["| " + " | ".join(keys) + " |", "|" + "---|" * len(keys)]
                md += ["| " + " | ".join(str(r.get(k, "")) for k in keys) + " |" for r in t]
            md.append("")
        md += ["## Table 3. ANCOVA p < 0.05 (not adjusted)", ""] + [s.strip() for s in sig]
        md += [""] + mixed.md_lines(t4, t4lines)
        md += flow.md_lines(flow_rows, blind_rows, flow_lines + pp_lines)
        (out / "trial_tables.md").write_text("\n".join(md) + "\n", encoding="utf-8")
        lines += ["", f"Saved: trial_tables.xlsx and trial_tables.md in {out}"]
    lines += [f"Table 3 lists ANCOVA p < {ALPHA}; NOT adjusted for multiple comparisons ({ntests} ANCOVA tests). " + note]
    if ECHO:
        print("\n".join(lines))
    return {"lines": lines, "table1": t1, "table2": t2, "table3": t3rows, "table4": t4, "flow": flow_rows, "blinding": blind_rows, "per_protocol": pp_lines,
            "note": note, "group": group, "arms": lab, "n_tests": ntests,
            "files": [str(Path(out_dir) / f) for f in ("trial_tables.xlsx", "trial_tables.md")] if out_dir else []}

