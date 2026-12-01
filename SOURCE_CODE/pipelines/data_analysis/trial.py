"""Trial tables for a two-arm trial (data_analysis menu 5).

Visits are column prefixes wkN_ (baseline = wk0). Outcomes are the score
columns from scores.py plus EQ-5D VAS and the FAAM self-ratings, if present.
Table 1: baseline by group: mean (SD), median [IQR] or n (%), SMD; no p-values.
Table 2: per outcome and follow-up: group means, change from baseline, raw
difference and difference in change (Welch), ANCOVA (follow-up ~ group +
baseline, OLS), Cohen's d at the visit (pooled SD).
Table 3: Table 2 rows with ANCOVA p < 0.05, NOT adjusted for multiple comparisons.
Differences are always the higher group code minus the lower one. Arm names
come only from KNOWN_ARMS (a study-team decision), marked 'assumed'.
Only per-group summaries are shown; never a single cell value.
"""
import math
import re

import numpy as np

from .compare import CompareError

ALPHA = 0.05
# Study-team decision (Session 53): ankle study, not labelled in the data file.
KNOWN_ARMS = {"Group_random_wk52": {"1": "Prolotherapy, assumed", "0": "Control, assumed"}}
ARM_NOTE = ("Arm labels assumed by the study team: 1 = dextrose prolotherapy, 0 = control; "
            "the data file has no label. If this is reversed, every difference changes sign.")
OUTCOMES = [
    ("CAIT_total", "CAIT total (0-30)"),
    ("FAAM_ADL_pct", "FAAM ADL (%)"),
    ("FAAM_Sport_pct", "FAAM Sport (%)"),
    ("FAAMScoreLiving", "FAAM ADL self-rated (0-100)"),
    ("FAAMScoreSport", "FAAM Sport self-rated (0-100)"),
    ("eq5d6", "EQ-5D VAS (0-100)"),
    ("SEBT_Anterior_pctLL", "SEBT anterior (% leg length)"),
    ("SEBT_Posteromedial_pctLL", "SEBT posteromedial (% leg length)"),
    ("SEBT_Posterolateral_pctLL", "SEBT posterolateral (% leg length)"),
    ("SEBT_composite_pctLL", "SEBT composite (% leg length)"),
]
BASELINE_VARS = [
    ("age", "Age (years)", "c"),
    ("Sex", "Sex (codebook: 1 = F, 0 = M)", "b"),
    ("BW", "Height (column BW, per codebook)", "c"),
    ("BH", "Weight (column BH, per codebook)", "c"),
    ("Body_Mass_Index_wk0", "BMI", "c"),
    ("wk0_SSA", "Social welfare (1 = yes)", "b"),
    ("wk0_CAIT0", "Affected side (1 = left, 0 = right)", "b"),
]


class TrialError(CompareError):
    pass


def _num(s):
    import pandas as pd
    return pd.to_numeric(s, errors="coerce")


def _lv(v):
    try:
        f = float(v)
        return str(int(f)) if f.is_integer() else str(v)
    except (TypeError, ValueError):
        return str(v)


def _f(v, nd=2):
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return ""
    return f"{v:.{nd}f}"


def fmt_p(p):
    return "<0.001" if p < 0.001 else f"{p:.3f}"


def visits(df):
    wks = set()
    for c in df.columns:
        m = re.match(r"^(wk\d+)_", str(c))
        if m:
            wks.add(m.group(1))
    return sorted(wks, key=lambda w: int(w[2:]))


def two_groups(col):
    import pandas as pd
    gn = _num(col)
    if gn.notna().sum() == col.notna().sum():
        g = gn
    else:
        g = col.map(lambda v: None if pd.isna(v) else str(v).strip())
    levels = sorted(g.dropna().unique())
    if len(levels) != 2:
        raise TrialError(f"the group column needs exactly 2 groups; it has {len(levels)}")
    return g, levels[0], levels[1]


def welch(a, b):
    """a - b with Welch 95% CI and p; None if not estimable."""
    from scipy import stats
    a, b = np.asarray(a, float), np.asarray(b, float)
    na, nb = len(a), len(b)
    if na < 2 or nb < 2:
        return None
    va, vb = a.var(ddof=1) / na, b.var(ddof=1) / nb
    se = math.sqrt(va + vb)
    if se == 0:
        return None
    d = a.mean() - b.mean()
    dfw = (va + vb) ** 2 / (va ** 2 / (na - 1) + vb ** 2 / (nb - 1))
    t = stats.t.ppf(1 - ALPHA / 2, dfw)
    return d, d - t * se, d + t * se, 2 * stats.t.sf(abs(d / se), dfw)


def ancova(y, g, b):
    """OLS y ~ 1 + g + b; group coefficient with 95% CI, p and n."""
    from scipy import stats
    y, g, b = (np.asarray(v, float) for v in (y, g, b))
    n = len(y)
    X = np.column_stack([np.ones(n), g, b])
    if n < 5 or np.linalg.matrix_rank(X) < 3:
        return None
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    resid = y - X @ beta
    dfr = n - 3
    cov = (resid @ resid / dfr) * np.linalg.inv(X.T @ X)
    se = math.sqrt(cov[1, 1])
    if se == 0:
        return None
    d = beta[1]
    t = stats.t.ppf(1 - ALPHA / 2, dfr)
    return d, d - t * se, d + t * se, 2 * stats.t.sf(abs(d / se), dfr), n


def _msd(a):
    return f"{a.mean():.1f} ({a.std(ddof=1):.1f})" if len(a) > 1 else ("-" if len(a) == 0 else f"{a.mean():.1f}")


def _miqr(a):
    if len(a) == 0:
        return "-"
    return f"{a.median():.1f} [{a.quantile(.25):.1f} to {a.quantile(.75):.1f}]"


def _smd_c(a, b):
    if len(a) < 2 or len(b) < 2:
        return None
    sd = math.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2)
    return (a.mean() - b.mean()) / sd if sd else None


def _smd_p(pa, pb):
    sd = math.sqrt((pa * (1 - pa) + pb * (1 - pb)) / 2)
    return (pa - pb) / sd if sd else None


def _ci(r):
    return "" if r is None else f"{r[0]:.2f} ({r[1]:.2f} to {r[2]:.2f})"


def _p(r):
    return "" if r is None else fmt_p(r[3])


def table1(df, is_hi, is_lo, H, L, baseline, stems):
    rows = [{"Characteristic": "N", H: str(int(is_hi.sum())), L: str(int(is_lo.sum())), "SMD": "", "Missing": ""}]
    items = [(c, lab, k) for c, lab, k in BASELINE_VARS if c in df.columns]
    items += [(f"{baseline}_{s}", f"{lab} at {baseline}", "c") for s, lab in stems]
    for col, lab, kind in items:
        x = _num(df[col])
        a, b = x[is_hi].dropna(), x[is_lo].dropna()
        miss = str(int(x[is_hi | is_lo].isna().sum()))
        if kind == "c":
            rows.append({"Characteristic": f"{lab}, mean (SD)", H: _msd(a), L: _msd(b),
                         "SMD": _f(_smd_c(a, b)), "Missing": miss})
            rows.append({"Characteristic": f"{lab}, median [IQR]", H: _miqr(a), L: _miqr(b),
                         "SMD": "", "Missing": ""})
        else:
            levels = sorted(x.dropna().unique())
            for i, lev in enumerate(levels):
                pa = float((a == lev).mean()) if len(a) else float("nan")
                pb = float((b == lev).mean()) if len(b) else float("nan")
                smd = _smd_p(pa, pb) if len(levels) == 2 and i == 1 and len(a) and len(b) else None
                rows.append({"Characteristic": f"{lab} = {_lv(lev)}, n (%)",
                             H: f"{int((a == lev).sum())} ({pa * 100:.1f}%)",
                             L: f"{int((b == lev).sum())} ({pb * 100:.1f}%)",
                             "SMD": _f(smd), "Missing": miss if i == 0 else ""})
    return rows


def _md_table(rows):
    if not rows:
        return "_(no rows)_\n"
    keys = list(rows[0].keys())
    out = ["| " + " | ".join(keys) + " |", "|" + "---|" * len(keys)]
    out += ["| " + " | ".join(str(r.get(k, "")) for k in keys) + " |" for r in rows]
    return "\n".join(out) + "\n"


def trial_tables(df, gi, out_dir=None):
    """Return {'lines', 'table1', 'table2', 'table3', 'files'}."""
    import pandas as pd
    gname = str(df.columns[gi])
    g, lo, hi = two_groups(df.iloc[:, gi])
    is_hi, is_lo = (g == hi), (g == lo)
    arms = KNOWN_ARMS.get(gname, {})

    def glabel(v):
        a = arms.get(_lv(v))
        return f"Group {_lv(v)}" + (f" ({a})" if a else "")

    H, L = glabel(hi), glabel(lo)
    wks = visits(df)
    baseline = "wk0" if "wk0" in wks else (wks[0] if wks else None)
    stems = [(s, lab) for s, lab in OUTCOMES if baseline and f"{baseline}_{s}" in df.columns]
    follow = [w for w in wks if w != baseline and any(f"{w}_{s}" in df.columns for s, _ in stems)]
    if not stems or not follow:
        raise TrialError("no outcome columns with a baseline (wk0_) and a follow-up (wkN_) were found; "
                         "expected e.g. wk0_CAIT_total and wk16_CAIT_total")
    t1 = table1(df, is_hi, is_lo, H, L, baseline, stems)
    t2, t3, short = [], [], []
    for s, lab in stems:
        b = _num(df[f"{baseline}_{s}"])
        for w in follow:
            col = f"{w}_{s}"
            if col not in df.columns:
                continue
            y = _num(df[col])
            y1, y0 = y[is_hi].dropna(), y[is_lo].dropna()
            c = y - b
            c1, c0 = c[is_hi].dropna(), c[is_lo].dropna()
            raw, chg = welch(y1, y0), welch(c1, c0)
            m = y.notna() & b.notna() & (is_hi | is_lo)
            anc = ancova(y[m], is_hi[m].astype(float), b[m])
            d = None
            if len(y1) > 1 and len(y0) > 1:
                sp = math.sqrt(((len(y1) - 1) * y1.var(ddof=1) + (len(y0) - 1) * y0.var(ddof=1))
                               / (len(y1) + len(y0) - 2))
                d = (y1.mean() - y0.mean()) / sp if sp else None
            t2.append({"Outcome": lab, "Visit": w, f"n {H}": len(y1), f"n {L}": len(y0),
                       f"Mean (SD) {H}": _msd(y1), f"Mean (SD) {L}": _msd(y0),
                       f"Change mean (SD) {H}": _msd(c1), f"Change mean (SD) {L}": _msd(c0),
                       "Raw diff (95% CI)": _ci(raw), "Raw p": _p(raw),
                       "Change diff (95% CI)": _ci(chg), "Change p": _p(chg),
                       "ANCOVA diff (95% CI)": _ci(anc), "ANCOVA p": _p(anc),
                       "ANCOVA n": anc[4] if anc else 0, "Cohen's d (visit)": _f(d)})
            short.append(f"  {lab} {w}: n {len(y1)}/{len(y0)}; ANCOVA {_ci(anc) or '-'} p {_p(anc) or '-'}; "
                         f"change {_ci(chg) or '-'} p {_p(chg) or '-'}; raw {_ci(raw) or '-'} p {_p(raw) or '-'}")
            if anc and anc[3] < ALPHA:
                t3.append({"Outcome": lab, "Visit": w, "ANCOVA diff (95% CI)": _ci(anc),
                           "ANCOVA p": _p(anc), "Change p": _p(chg), "Raw p": _p(raw),
                           "Direction": f"higher in {H}" if anc[0] > 0 else f"higher in {L}"})
    n_tests = sum(1 for r in t2 if r["ANCOVA p"])
    arm_line = ARM_NOTE if arms else "Group codes only: check which code is which arm before reading a direction."
    foot = (f"Table 3 lists ANCOVA p < {ALPHA}; NOT adjusted for multiple comparisons "
            f"({n_tests} ANCOVA tests). Differences = {H} - {L}. {arm_line}")
    lines = [f"Trial tables - group column: {gname}; differences = {H} - {L}",
             arm_line,
             f"Baseline: {baseline}; follow-ups: {', '.join(follow)}",
             "", "Table 1 (baseline by group; no p-values):"]
    lines += [f"  {r['Characteristic']}: {H} {r[H]} | {L} {r[L]}" + (f" | SMD {r['SMD']}" if r["SMD"] else "")
              for r in t1]
    lines += ["", "Table 2 (ANCOVA = follow-up ~ group + baseline; Welch for change and raw differences):"]
    lines += short
    lines += ["", f"Table 3 (ANCOVA p < {ALPHA}; NOT adjusted for multiple comparisons, {n_tests} tests):"]
    lines += [f"  {r['Outcome']} {r['Visit']}: {r['ANCOVA diff (95% CI)']} p {r['ANCOVA p']} "
              f"(change p {r['Change p'] or '-'}, raw p {r['Raw p'] or '-'}); {r['Direction']}" for r in t3] or ["  none"]
    files = []
    if out_dir is not None:
        try:
            from pathlib import Path
            out = Path(out_dir)
            out.mkdir(parents=True, exist_ok=True)
            xlsx = out / "trial_tables.xlsx"
            with pd.ExcelWriter(xlsx) as wr:
                for name, rows in (("Table1", t1), ("Table2", t2), ("Table3", t3)):
                    pd.DataFrame(rows or [{"note": "no rows"}]).to_excel(wr, sheet_name=name, index=False)
                pd.DataFrame([{"note": foot}]).to_excel(wr, sheet_name="Notes", index=False)
            md = out / "trial_tables.md"
            md.write_text(f"# Trial tables\n\nGroup column: {gname}. {foot}\n\n"
                          f"## Table 1. Baseline characteristics\n\n{_md_table(t1)}\n"
                          f"## Table 2. Outcomes by visit\n\n{_md_table(t2)}\n"
                          f"## Table 3. Significant effects (unadjusted)\n\n{_md_table(t3)}\n{foot}\n",
                          encoding="utf-8")
            files = [xlsx, md]
            lines += ["", f"Saved: {xlsx.name} and {md.name} in {out}"]
        except Exception as e:  # noqa: BLE001
            lines += ["", f"Tables not saved: {type(e).__name__}: {e}"]
    lines += [foot]
    return {"lines": lines, "table1": t1, "table2": t2, "table3": t3, "files": files}
