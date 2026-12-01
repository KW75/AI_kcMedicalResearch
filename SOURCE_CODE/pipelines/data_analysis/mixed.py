"""Mixed model across follow-up visits: Table 4 of Trial tables (Session 53 cont. 40, PR #167).

One model per outcome, all follow-up visits together:
    follow-up ~ visit x group + baseline, random intercept per patient
(statsmodels MixedLM, REML, z-based 95% CI). Reports the group difference at each
visit, the average over visits and the group x visit p (does the difference change
over time?). Patients with some missing follow-up visits stay in (missing at random
assumed). Never raises; no cell value is printed.
"""
from __future__ import annotations

import warnings

import numpy as np
import pandas as pd
from scipy import stats

MIN_PATIENTS = 10
MIN_PER_ARM = 3
HEAD = ("Table 4 (mixed model: follow-up ~ visit x group + baseline, random intercept per patient; "
        "all follow-up visits together):")
AVERAGE = "all (average)"


def _load():
    import statsmodels.api as sm
    return sm


def _f(v, d=2):
    return "-" if v is None or v != v else f"{v:.{d}f}"


def _fit(sm, y, X, ids):
    last = None
    for meth in ("lbfgs", "bfgs", "powell"):
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                r = sm.MixedLM(y, X, groups=ids).fit(reml=True, method=meth)
        except Exception:
            continue
        if getattr(r, "converged", False):
            return r, True
        last = last or r
    return last, False


def _contrast(fe, cov, L):
    b = float(L @ fe)
    var = float(L @ cov @ L)
    if not var > 0:
        return None
    se = np.sqrt(var)
    z = stats.norm.ppf(0.975)
    return b, b - z * se, b + z * se, float(2 * stats.norm.sf(abs(b / se)))


def _one(sm, df, arm, base, vis, sfx):
    x = pd.to_numeric(df[f"{base}_{sfx}"], errors="coerce").values
    parts = []
    for k, v in enumerate(vis):
        y = pd.to_numeric(df[f"{v}_{sfx}"], errors="coerce").values
        parts.append(pd.DataFrame({"id": np.arange(len(df)), "k": k, "y": y, "g": arm, "base": x}))
    long = pd.concat(parts, ignore_index=True).dropna()
    per_arm = long.groupby("g")["id"].nunique()
    if long["id"].nunique() < MIN_PATIENTS or len(per_arm) < 2 or per_arm.min() < MIN_PER_ARM:
        return None, "too few patients"
    X = pd.DataFrame({"const": 1.0}, index=long.index)
    for k in range(1, len(vis)):
        X[f"visit_{k}"] = (long["k"] == k).astype(float)
    X["group"] = long["g"].astype(float)
    for k in range(1, len(vis)):
        X[f"group_x_visit_{k}"] = X["group"] * X[f"visit_{k}"]
    X["baseline"] = long["base"].astype(float)
    names = list(X.columns)
    res, conv = _fit(sm, long["y"].astype(float), X, long["id"])
    if res is None:
        return None, "model did not fit"
    fe = res.fe_params
    fe = np.asarray(fe.loc[names] if hasattr(fe, "loc") else np.asarray(fe)[:len(names)], float)
    cp = res.cov_params()
    if hasattr(cp, "loc"):
        cov = np.asarray(cp.loc[names, names], float)
    else:
        cov = np.asarray(cp, float)[:len(names), :len(names)]
    gi = names.index("group")
    Ls = []
    for k in range(len(vis)):
        L = np.zeros(len(names))
        L[gi] = 1.0
        if k:
            L[names.index(f"group_x_visit_{k}")] = 1.0
        Ls.append(L)
    per = [_contrast(fe, cov, L) for L in Ls]
    avg = _contrast(fe, cov, np.mean(Ls, axis=0))
    ii = [names.index(f"group_x_visit_{k}") for k in range(1, len(vis))]
    try:
        b = fe[ii]
        V = cov[np.ix_(ii, ii)]
        stat = float(b @ np.linalg.solve(V, b))
        pint = float(stats.chi2.sf(stat, len(ii)))
    except (np.linalg.LinAlgError, ValueError):
        pint = None
    return {"per": per, "avg": avg, "pint": pint, "conv": conv,
            "patients": int(long["id"].nunique()), "obs": int(len(long))}, None


def mixed_table(df, codes, a1, a0, base, fups, outcomes, lab):
    """(rows, lines) for Table 4. Never raises."""
    lines = [HEAD]
    if len(fups or []) < 2:
        return [], lines + ["  not run: needs at least 2 follow-up visits"]
    try:
        sm = _load()
    except Exception:
        return [], lines + ["  not run: statsmodels is not installed (pip install statsmodels)"]
    cols = {str(c) for c in df.columns}
    arm = pd.Series(codes).map({a1: 1.0, a0: 0.0}).values
    rows, nfit, nconv = [], 0, 0
    for o in outcomes or []:
        sfx = o.get("suffix")
        olab = o.get("label") or sfx
        vis = [v for v in fups if f"{v}_{sfx}" in cols]
        if f"{base}_{sfx}" not in cols or len(vis) < 2:
            continue
        try:
            r, why = _one(sm, df, arm, base, vis, sfx)
        except Exception as e:
            r, why = None, f"model did not fit ({type(e).__name__})"
        if r is None:
            lines.append(f"  {olab}: not run ({why})")
            continue
        nfit += 1
        if not r["conv"]:
            nconv += 1
        flag = "" if r["conv"] else " (model did not converge - treat with caution)"
        for v, e in list(zip(vis, r["per"])) + [(AVERAGE, r["avg"])]:
            rows.append({"Outcome": olab, "Visit": v,
                         "Mixed diff (95% CI)": f"{_f(e[0])} ({_f(e[1])} to {_f(e[2])})" if e else "-",
                         "Mixed p": _f(e[3], 3) if e else "-",
                         "Group x visit p": _f(r["pint"], 3) if v == AVERAGE else "",
                         "Patients": r["patients"], "Observations": r["obs"],
                         "Converged": "yes" if r["conv"] else "no"})
        a = r["avg"]
        visits = ", ".join(f"{v} {_f(e[0])} p {_f(e[3], 3)}" if e else f"{v} -" for v, e in zip(vis, r["per"]))
        avg_txt = f"{_f(a[0])} ({_f(a[1])} to {_f(a[2])}) p {_f(a[3], 3)}" if a else "-"
        lines.append(f"  {olab}: average {avg_txt}; {visits}; group x visit p {_f(r['pint'], 3)}{flag}")
    if len(lines) == 1:
        lines.append("  none")
    lines.append(f"  {nfit} mixed model(s); differences = {lab[a1]} - {lab[a0]}; z-based 95% CI; p NOT adjusted "
                 "for multiple comparisons; patients with missing follow-up visits kept (missing at random assumed)."
                 + (f" {nconv} model(s) did not converge." if nconv else ""))
    return rows, lines


def md_lines(rows, lines):
    out = ["## Table 4. Mixed model (all follow-up visits)", ""]
    if not rows:
        return out + [l.strip() for l in lines[1:]] + [""]
    keys = list(rows[0])
    out += ["| " + " | ".join(keys) + " |", "|" + "---|" * len(keys)]
    out += ["| " + " | ".join(str(r.get(k, "")) for k in keys) + " |" for r in rows]
    return out + ["", lines[-1].strip(), ""]
