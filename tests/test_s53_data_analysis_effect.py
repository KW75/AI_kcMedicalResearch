"""Session 53 B4: data_analysis Effect size (effect.py, menu 2, small groups).

Pinned:
- The effect size follows the test Comparison picks: Welch t -> Hedges' g with
  95% CI; Mann-Whitney U -> rank-biserial r; one-way ANOVA -> eta-squared;
  Kruskal-Wallis -> epsilon-squared; 2 x 2 -> odds ratio (Woolf CI) and risk
  difference (Wald CI), 0.5 added to every cell for the odds ratio when a cell
  is 0; larger tables -> Cramer's V.
- Two groups: the first group in order is the reference; positive = the second
  group is higher.
- The numbers pinned here were identical on the venv (scipy 1.17.1) and the
  CI pins (scipy 1.13.1) in s53_look6.
- A continuous group with fewer than 3 values shows only its n.
"""
from datetime import datetime
from pathlib import Path

import pandas as pd
import pytest
from scipy import stats

import main

ROOT = Path(main.__file__).resolve().parents[1]
README = ROOT / "Readme" / "readme_data_analysis_pipeline.txt"
NOW = datetime(2026, 11, 28, 9, 30, 0)
A = [5.1, 4.9, 6.2, 5.8, 6.0, 5.5, 5.3, 6.1]          # B3 samples
B = [6.8, 7.1, 6.5, 7.4, 6.9, 7.0, 7.3, 6.6]
C = [5.9, 6.3, 6.1, 6.7, 6.0, 6.4, 6.2, 6.5]
SKEW = [1, 1, 1, 2, 2, 3, 9, 15]
PA = [5.1, 4.8, 6.2, 5.9, 5.5, 6.8, 4.9, 5.7, 6.1, 5.3]   # s53_look6 samples
PB = [6.4, 7.1, 6.9, 5.8, 7.5, 6.6, 7.0, 6.3, 7.8, 6.7]
T1 = [1, 2, 2, 3, 3, 3]
T2 = [2, 3, 3, 4, 4, 5]


def _e():
    from pipelines.data_analysis import effect
    return effect


def _c():
    from pipelines.data_analysis import compare
    return compare


def _cli():
    from pipelines.data_analysis import cli
    return cli


def _groups(*samples):
    y, g = [], []
    for lab, s in zip("ABCDEFGHIJ", samples):
        y += [float(v) for v in s]
        g += [lab] * len(s)
    return pd.Series(y, name="score"), pd.Series(g, name="group")


def _from_table(table, groups):
    y, g = [], []
    for o, row in zip(("neg", "pos", "unk"), table):
        for lab, n in zip(groups, row):
            y += [o] * n
            g += [lab] * n
    return pd.Series(y, name="outcome"), pd.Series(g, name="group")


# --- formulas (numbers from s53_look6) -------------------------------------------------

def test_hedges_g_with_ci():
    g, low, high = _e().hedges_g(PA, PB)
    assert g == pytest.approx(1.85100488, rel=1e-8)
    assert low == pytest.approx(0.8034678877, rel=1e-8)
    assert high == pytest.approx(2.898541873, rel=1e-8)


def test_rank_biserial_sign():
    e = _e()
    assert e.rank_biserial(PA, PB) == pytest.approx(0.84)
    assert e.rank_biserial(PB, PA) == pytest.approx(-0.84)


def test_rank_biserial_with_ties():
    assert _e().rank_biserial(T1, T2) == pytest.approx(1 - 14 / 36)


def test_odds_ratio_and_risk_difference():
    r = _e().two_by_two([[11, 5], [6, 12]])
    assert r["or"] == pytest.approx(4.4)
    assert r["or_low"] == pytest.approx(1.040934842, rel=1e-8)
    assert r["or_high"] == pytest.approx(18.59866652, rel=1e-8)
    assert r["rd"] == pytest.approx(6 / 17)
    assert r["rd_low"] == pytest.approx(0.03906382342, rel=1e-8)
    assert r["rd_high"] == pytest.approx(0.6668185295, rel=1e-8)
    assert r["corrected"] is False


def test_zero_cell_adds_half_for_the_odds_ratio():
    r = _e().two_by_two([[6, 7], [5, 0]])
    assert r["corrected"] is True
    assert r["or"] == pytest.approx(0.07878787879, rel=1e-8)
    assert r["or_low"] == pytest.approx(0.003622118354, rel=1e-8)
    assert r["or_high"] == pytest.approx(1.713784376, rel=1e-8)
    assert r["rd"] == pytest.approx(-0.4545454545, rel=1e-8)
    assert r["rd_low"] == pytest.approx(-0.7487976356, rel=1e-8)
    assert r["rd_high"] == pytest.approx(-0.1602932735, rel=1e-8)


def test_cramers_v_2x3():
    assert _e().cramers_v([[10, 6, 3], [4, 9, 8]]) == pytest.approx(0.3659764241, rel=1e-8)


def test_cramers_v_3x3():
    v = _e().cramers_v([[8, 3, 2], [4, 7, 3], [2, 4, 9]])
    assert v == pytest.approx(0.3752201517, rel=1e-8)


# --- effect(): the effect size follows the test -----------------------------------------

def test_effect_welch_gives_hedges_g():
    e = _e()
    r = e.effect(*_groups(A, B))
    assert r["test"] == "Welch t test" and r["name"] == "Hedges' g"
    assert r["value"] == pytest.approx(e.hedges_g(A, B)[0])
    assert r["value"] > 0


def test_effect_mann_whitney_gives_rank_biserial():
    r = _e().effect(*_groups(A, SKEW))
    assert r["test"] == "Mann-Whitney U" and r["name"] == "Rank-biserial r"
    assert r["value"] == pytest.approx(-0.5)


def test_effect_anova_gives_eta_squared():
    r = _e().effect(*_groups(A, B, C))
    assert r["test"] == "One-way ANOVA" and r["name"] == "Eta-squared"
    f = float(stats.f_oneway(A, B, C).statistic)
    assert r["value"] == pytest.approx(2 * f / (2 * f + 21), rel=1e-10)


def test_effect_kruskal_gives_epsilon_squared():
    r = _e().effect(*_groups(A, B, SKEW))
    assert r["test"] == "Kruskal-Wallis" and r["name"] == "Epsilon-squared"
    assert r["value"] == pytest.approx(8.9795206972 / 23, rel=1e-8)


def test_effect_2x2_gives_odds_ratio_and_risk_difference():
    r = _e().effect(*_from_table([[11, 5], [6, 12]], "AB"))
    assert r["test"].startswith("Chi-square test with Yates")
    assert r["odds_ratio"] == pytest.approx(4.4)
    assert r["risk_difference"] == pytest.approx(6 / 17)
    assert "Outcome counted: outcome = pos; B vs A (reference)" in "\n".join(r["lines"])


def test_effect_zero_cell_says_half_added():
    r = _e().effect(*_from_table([[6, 7], [5, 0]], "AB"))
    assert r["test"] == "Fisher's exact test"
    assert r["corrected"] is True
    assert "0.5 was added to every cell" in "\n".join(r["lines"])


def test_effect_larger_table_gives_cramers_v():
    r = _e().effect(*_from_table([[10, 6, 3], [4, 9, 8]], "ABC"))
    assert r["name"] == "Cramer's V"
    assert r["value"] == pytest.approx(0.3659764241, rel=1e-8)


def test_effect_lines_name_the_test_and_direction():
    text = "\n".join(_e().effect(*_groups(A, B))["lines"])
    assert "Effect size: score by group" in text
    assert "Test (from Comparison): Welch t test" in text
    assert "positive = B higher than A" in text


# --- privacy: small groups ----------------------------------------------------------

def test_small_group_shows_only_n():
    y = pd.Series([10.0, 30.0] + B, name="score")
    g = pd.Series(["A", "A"] + ["B"] * 8, name="group")
    text = "\n".join(_c().compare(y, g)["lines"])
    assert "hidden (n < 3)" in text
    for gone in ("20.00", "14.14", "15.00", "25.00"):
        assert gone not in text


# --- the analysis menu in run() -------------------------------------------------------

def _csv():
    rows = [f"{v},A" for v in A] + [f"{v},B" for v in B]
    return "score,group\n" + "\n".join(rows) + "\n"


def _run_cli(tmp_path, text, answers):
    d = tmp_path / "input" / "data_analysis"
    d.mkdir(parents=True)
    (d / "a.csv").write_text(text, encoding="utf-8")
    answers = list(answers)
    asked = []

    def fake_input(prompt):
        asked.append(prompt)
        if not answers:
            raise AssertionError(f"unexpected question: {prompt}")
        return answers.pop(0)
    lines = []
    _cli().run(tmp_path, say=lines.append, input_fn=fake_input, now=NOW)
    log = tmp_path / "reports" / "data_analysis" / "20261128_093000" / "run.log"
    return "\n".join(lines), asked, (log.read_text(encoding="utf-8") if log.exists() else "")


def test_menu_prompt_offers_effect_size(tmp_path):
    _, asked, _ = _run_cli(tmp_path, _csv(), ["0"])
    assert "2 = Effect size" in asked[0]


def test_menu_runs_an_effect_size_and_logs_it(tmp_path):
    out, asked, log = _run_cli(tmp_path, _csv(), ["2", "1", "2", "0"])
    assert "Hedges' g (B vs A)" in out and "Hedges' g (B vs A)" in log
    assert sum(p.startswith("Analysis") for p in asked) == 2


def test_menu_shows_why_an_effect_size_was_not_run(tmp_path):
    out, _, _ = _run_cli(tmp_path, _csv(), ["2", "2", "1", "0"])
    assert "Effect size not run" in out and "must be categorical" in out


def test_menu_effect_size_never_shows_a_single_cell(tmp_path):
    text = ("name,weight,group\nZebedee Quill,123.456,A\nAnn Lee,80.5,A\n"
            "Bo Chan,70.25,B\nCy Wu,90.75,B\n")
    out, _, log = _run_cli(tmp_path, text, ["1", "2", "3", "2", "2", "3", "0"])
    assert "Rank-biserial r" in out
    for secret in ("Zebedee", "123.456", "101.98"):
        assert secret not in out and secret not in log


# --- readme -------------------------------------------------------------------------

def test_readme_describes_the_effect_sizes():
    flat = " ".join(README.read_text(encoding="utf-8").split())
    for s in ("3.8 Effect size", "Hedges' g", "rank-biserial", "eta-squared",
              "epsilon-squared", "Woolf", "Cramer's V", "hidden (n < 3)"):
        assert s in flat, s
