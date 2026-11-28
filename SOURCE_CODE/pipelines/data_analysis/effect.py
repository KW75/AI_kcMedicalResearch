"""Data analysis B4: Effect size - how big the difference is, for the test picked.

effect() first runs compare.compare() on the same two columns, so the effect
size always belongs to the test the Comparison rules picked
(Readme/readme_data_analysis_pipeline.txt, section 3.8):
  Welch t test   -> Hedges' g, 95% CI (pooled SD, normal approximation)
  Mann-Whitney U -> rank-biserial r = 1 - 2 U / (n1 n2)
  One-way ANOVA  -> eta-squared = between-group / total sum of squares
  Kruskal-Wallis -> epsilon-squared = H / (n - 1)
  2 x 2 table    -> odds ratio (Woolf 95% CI) and risk difference (Wald 95% CI);
                    if a cell is 0, 0.5 is added to every cell for the odds ratio
  larger table   -> Cramer's V (chi-square without continuity correction)
With two groups the first group in order is the reference: a positive value
means the second group is higher. The formulas are written out here; s53_look6
found them identical on scipy 1.17.1 and 1.13.1 (CI pins). scipy's odds_ratio
is not used: with a zero cell it gives 0 and no upper limit.
"""
from __future__ import annotations

import math

import numpy as np
from scipy import stats

from . import compare
from .compare import CompareError, fmt, label

Z975 = float(stats.norm.ppf(0.975))


def hedges_g(ref, other):
    """(g, low, high): other minus ref over the pooled SD, small-sample corrected."""
    x = np.asarray(ref, dtype=float)
    y = np.asarray(other, dtype=float)
    n1, n2 = len(x), len(y)
    sp = math.sqrt(((n1 - 1) * x.var(ddof=1) + (n2 - 1) * y.var(ddof=1)) / (n1 + n2 - 2))
    if sp == 0:
        raise CompareError("the pooled SD is 0, so Hedges' g cannot be computed.")
    g = (1 - 3 / (4 * (n1 + n2) - 9)) * (y.mean() - x.mean()) / sp
    se = math.sqrt((n1 + n2) / (n1 * n2) + g * g / (2 * (n1 + n2)))
    return float(g), float(g - Z975 * se), float(g + Z975 * se)


def rank_biserial(ref, other) -> float:
    """1 - 2 U / (n1 n2) with U of ref; positive = other tends to be higher."""
    x = np.asarray(ref, dtype=float)
    y = np.asarray(other, dtype=float)
    u = float(stats.mannwhitneyu(x, y, alternative="two-sided").statistic)
    return 1 - 2 * u / (len(x) * len(y))


def eta_squared(samples) -> float:
    xs = [np.asarray(s, dtype=float) for s in samples]
    allv = np.concatenate(xs)
    m = allv.mean()
    ssb = sum(len(x) * (x.mean() - m) ** 2 for x in xs)
    return float(ssb / ((allv - m) ** 2).sum())


def epsilon_squared(samples) -> float:
    xs = [np.asarray(s, dtype=float) for s in samples]
    n = sum(len(x) for x in xs)
    return float(stats.kruskal(*xs).statistic) / (n - 1)


def two_by_two(table) -> dict:
    """Rows: outcome (not counted, counted); columns: groups (reference, other)."""
    t = np.asarray(table, dtype=float)
    (neg_r, neg_o), (pos_r, pos_o) = t
    n_r, n_o = neg_r + pos_r, neg_o + pos_o
    p_r, p_o = pos_r / n_r, pos_o / n_o
    rd = p_o - p_r
    se_rd = math.sqrt(p_r * (1 - p_r) / n_r + p_o * (1 - p_o) / n_o)
    corrected = bool((t == 0).any())
    add = 0.5 if corrected else 0.0
    a, b, c, d = pos_o + add, neg_o + add, pos_r + add, neg_r + add
    odds = (a * d) / (b * c)
    se = math.sqrt(1 / a + 1 / b + 1 / c + 1 / d)
    return {"or": float(odds),
            "or_low": float(math.exp(math.log(odds) - Z975 * se)),
            "or_high": float(math.exp(math.log(odds) + Z975 * se)),
            "rd": float(rd), "rd_low": float(rd - Z975 * se_rd),
            "rd_high": float(rd + Z975 * se_rd),
            "p_ref": float(p_r), "p_other": float(p_o), "corrected": corrected}


def cramers_v(table) -> float:
    t = np.asarray(table, dtype=float)
    chi2 = float(stats.chi2_contingency(t, correction=False)[0])
    return math.sqrt(chi2 / (t.sum() * (min(t.shape) - 1)))


def effect(y, g) -> dict:
    """The effect size for the test compare() picks; the lines say what was done."""
    res = compare.compare(y, g)
    yname, gname = str(y.name), str(g.name)
    test, groups = res["test"], res["groups"]
    lines = [f"Effect size: {yname} by {gname}", res["lines"][1],
             f"Test (from Comparison): {test}", ""]
    out = {"test": test, "groups": groups}
    if "samples" in res:
        xs = res["samples"]
        if test == "Welch t test":
            ref, oth = groups
            gv, lo, hi = hedges_g(xs[0], xs[1])
            lines += [f"Hedges' g ({oth} vs {ref}) = {fmt(gv)}, 95% CI {fmt(lo)} to {fmt(hi)}",
                      f"  positive = {oth} higher than {ref}; pooled SD, small-sample "
                      "correction, approximate CI"]
            out.update(name="Hedges' g", value=gv, low=lo, high=hi)
        elif test == "Mann-Whitney U":
            ref, oth = groups
            v = rank_biserial(xs[0], xs[1])
            lines += [f"Rank-biserial r ({oth} vs {ref}) = {fmt(v)}",
                      f"  positive = {oth} tends to be higher than {ref}; from -1 to 1"]
            out.update(name="Rank-biserial r", value=v)
        elif test == "One-way ANOVA":
            v = eta_squared(xs)
            lines += [f"Eta-squared = {fmt(v)}",
                      "  share of the outcome's variance explained by the groups (0 to 1)"]
            out.update(name="Eta-squared", value=v)
        else:
            v = epsilon_squared(xs)
            lines += [f"Epsilon-squared = {fmt(v)}",
                      "  rank-based, from the Kruskal-Wallis H (0 to 1)"]
            out.update(name="Epsilon-squared", value=v)
    else:
        table = res["table"]
        if table.shape == (2, 2):
            ref, oth = groups
            event = label(res["outcomes"][1])
            r = two_by_two(table)
            lines += [f"Outcome counted: {yname} = {event}; {oth} vs {ref} (reference)",
                      f"Risk of {event}: {ref} {r['p_ref'] * 100:.1f}%, "
                      f"{oth} {r['p_other'] * 100:.1f}%",
                      f"Odds ratio = {fmt(r['or'])}, 95% CI {fmt(r['or_low'])} to "
                      f"{fmt(r['or_high'])} (Woolf)",
                      f"Risk difference = {r['rd'] * 100:.1f} percentage points, 95% CI "
                      f"{r['rd_low'] * 100:.1f} to {r['rd_high'] * 100:.1f} (Wald)"]
            if r["corrected"]:
                lines.append("A cell is 0: 0.5 was added to every cell for the odds ratio only. "
                             "The risk difference uses the counts as they are; its Wald CI may "
                             "be too narrow.")
            out.update(name="Odds ratio", value=r["or"], odds_ratio=r["or"],
                       risk_difference=r["rd"], corrected=r["corrected"], detail=r)
        else:
            v = cramers_v(table)
            lines += [f"Cramer's V = {fmt(v)}",
                      "  0 = no association, 1 = complete; chi-square without continuity "
                      "correction"]
            out.update(name="Cramer's V", value=v)
    out["lines"] = lines
    return out
