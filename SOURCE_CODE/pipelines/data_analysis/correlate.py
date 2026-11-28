"""Data analysis B5: Correlation - how two numeric columns move together.

Every number comes from scipy / numpy; no AI model is used. The test is picked
by fixed rules (Readme/readme_data_analysis_pipeline.txt, section 3.9):
  both columns continuous and both look normal (Shapiro-Wilk p >= 0.05)
      -> Pearson r
  otherwise (a column of whole-number codes, or not normal) -> Spearman rho
Only rows with both values present are used; at least MIN_PAIRS pairs.
95% CI by the Fisher z transformation; for Spearman the standard error is
sqrt(1.06 / (n - 3)) (Fieller, Hartley and Pearson), an approximation.
Printed: n, the coefficient, its CI and p; never a single cell value.
s53_look7 found every number here identical on scipy 1.17.1 and 1.13.1 (CI
pins). A constant column is refused before scipy is called (scipy returns nan
with a warning); a coefficient of 1 or -1 gets no CI.
"""
from __future__ import annotations

import math

import numpy as np
from pandas.api.types import is_bool_dtype, is_numeric_dtype
from scipy import stats

from .compare import ALPHA, CompareError, check_normal, fmt, format_p
from .table import describe_column

MIN_PAIRS = 5
SPEARMAN_SE_FACTOR = 1.06
Z975 = float(stats.norm.ppf(0.975))


def fisher_ci(r, n, factor=1.0):
    """(low, high) by Fisher z; None when r is 1 or -1, or n is 3 or less."""
    r = float(r)
    if n <= 3 or abs(r) >= 1 - 1e-12:
        return None
    z = math.atanh(r)
    se = math.sqrt(factor / (n - 3))
    return math.tanh(z - Z975 * se), math.tanh(z + Z975 * se)


def _kind(s, which) -> str:
    """'continuous' or 'categorical' (whole-number codes); refuses other columns."""
    kind = describe_column(s)["kind"]
    if is_bool_dtype(s):
        shown = "true/false"
    elif not is_numeric_dtype(s) and kind == "categorical":
        shown = "text"
    else:
        shown = kind
    if shown not in ("continuous", "categorical"):
        raise CompareError(f"the {which} column must be numeric (continuous or whole-number "
                           f"codes); {s.name} is {shown}.")
    return kind


def _kind_word(kind) -> str:
    return "continuous" if kind == "continuous" else "whole-number codes"


def _yes_no(check) -> str:
    ok, why = check
    return ("yes" if ok else "no") + f" ({why})"


def correlate(x, y) -> dict:
    """Pearson r or Spearman rho between two numeric columns; the lines say what was done."""
    x = x.reset_index(drop=True)
    y = y.reset_index(drop=True)
    xname, yname = str(x.name), str(y.name)
    xk = _kind(x, "first")
    yk = _kind(y, "second")
    mask = (x.notna() & y.notna()).to_numpy()
    n_all, n = int(len(x)), int(mask.sum())
    if n < MIN_PAIRS:
        raise CompareError(f"only {n} rows have both values; a correlation needs at least "
                           f"{MIN_PAIRS} pairs.")
    xv = x[mask].astype(float).to_numpy()
    yv = y[mask].astype(float).to_numpy()
    for name, v in ((xname, xv), (yname, yv)):
        if np.ptp(v) == 0:
            raise CompareError(f"{name} has the same value in every pair used; "
                               "nothing to correlate.")
    cx, cy = check_normal(xv), check_normal(yv)
    reasons = []
    for name, kind, (ok, why) in ((xname, xk, cx), (yname, yk, cy)):
        if kind != "continuous":
            reasons.append(f"{name} is whole-number codes")
        elif not ok:
            reasons.append(f"{name} does not look normal ({why})")
    if reasons:
        res = stats.spearmanr(xv, yv)
        test, sname, factor = "Spearman rho", "rho", SPEARMAN_SE_FACTOR
        why = "; ".join(reasons)
        ci_note = "Fisher z, SE sqrt(1.06 / (n - 3)), approximate"
    else:
        res = stats.pearsonr(xv, yv)
        test, sname, factor = "Pearson r", "r", 1.0
        why = f"both columns continuous and look normal (Shapiro-Wilk p >= {ALPHA})"
        ci_note = "Fisher z"
    r, p = float(res[0]), float(res[1])
    ci = fisher_ci(r, n, factor)
    left = n_all - n
    used = f"Pairs used: {n} of {n_all}"
    if left:
        used += f" ({left} left out: a value missing)"
    ci_text = (f"95% CI {fmt(ci[0])} to {fmt(ci[1])} ({ci_note})" if ci
               else "95% CI not available (the coefficient is 1 or -1)")
    ps = format_p(p)
    p_text = f"p {ps}" if ps.startswith("<") else f"p = {ps}"
    lines = [f"Correlation: {xname} and {yname}", used,
             f"Columns: {xname} {_kind_word(xk)}, {yname} {_kind_word(yk)}",
             f"Normal? {xname}: {_yes_no(cx)}; {yname}: {_yes_no(cy)}",
             "", f"Test: {test} - {why}",
             f"Result: {sname} = {fmt(r)}, {ci_text}, {p_text}"]
    return {"test": test, "why": why, "stat_name": sname, "r": r, "p": p, "ci": ci,
            "low": ci[0] if ci else None, "high": ci[1] if ci else None,
            "n_used": n, "n_left": left, "lines": lines}
