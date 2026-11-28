"""Session 53 B5: data_analysis Correlation (correlate.py, menu 3).

Pinned:
- Both columns continuous and both normal (Shapiro-Wilk p >= 0.05) -> Pearson r;
  otherwise (whole-number codes, or not normal) -> Spearman rho.
- 95% CI by Fisher z; Spearman uses SE sqrt(1.06 / (n - 3)); no CI at 1 or -1.
- Only rows with both values; at least 5 pairs; constant, text and true/false
  columns are refused before scipy is called.
- The numbers pinned here were identical on the venv (scipy 1.17.1) and the
  CI pins (scipy 1.13.1) in s53_look7.
- Only n and summary numbers are printed; never a single cell value.
"""
from datetime import datetime
from pathlib import Path

import pandas as pd
import pytest

import main

ROOT = Path(main.__file__).resolve().parents[1]
README = ROOT / "Readme" / "readme_data_analysis_pipeline.txt"
NOW = datetime(2026, 11, 28, 9, 30, 0)
X = [52.1, 47.3, 60.8, 55.2, 49.9, 58.4, 44.7, 62.3, 51.6, 56.9,
     48.2, 53.7, 59.1, 46.5, 54.8, 57.6, 50.3, 61.2, 45.9, 52.8]
Y = [120.0, 112.0, 135.0, 128.0, 118.0, 131.0, 108.0, 140.0, 121.0, 126.0,
     115.0, 124.0, 133.0, 111.0, 125.0, 130.0, 117.0, 138.0, 110.0, 122.0]
W = [3.1, 8.4, 2.2, 6.7, 5.0, 1.9, 7.3, 4.4, 9.1, 2.8,
     6.1, 3.9, 8.8, 5.5, 1.2, 7.9, 4.7, 2.5, 6.6, 5.8]
CODES = [1, 2, 2, 3, 3, 3, 4, 4, 5, 5, 1, 2, 3, 4, 5, 2, 3, 4, 3, 2]
SKEW = [1, 1, 1, 2, 2, 3, 9, 15, 1, 2, 1, 4, 2, 1, 30, 2, 1, 3, 1, 2]
PRIV = ("name,weight,height\nZebedee Quill,123.456,1.81\nAnn Lee,80.5,1.75\n"
        "Bo Chan,70.25,1.62\nCy Wu,90.75,1.88\nDi Ho,65.5,1.59\nEd Ng,77.125,1.70\n")


def _cr():
    from pipelines.data_analysis import correlate
    return correlate


def _cli():
    from pipelines.data_analysis import cli
    return cli


def _s(values, name):
    return pd.Series([float(v) for v in values], name=name)


# --- Fisher z CI ---------------------------------------------------------------------

def test_fisher_ci_matches_scipy_pearson_ci():
    low, high = _cr().fisher_ci(0.9871130692, 5)
    assert low == pytest.approx(0.8121144788, rel=1e-7)
    assert high == pytest.approx(0.9991890389, rel=1e-7)


def test_fisher_ci_none_at_one():
    cr = _cr()
    assert cr.fisher_ci(1.0, 20) is None
    assert cr.fisher_ci(-1.0, 20) is None


# --- which test ------------------------------------------------------------------------

def test_pearson_when_both_continuous_and_normal():
    r = _cr().correlate(_s(X, "x"), _s(Y, "y"))
    assert r["test"] == "Pearson r"
    assert r["r"] == pytest.approx(0.993052068, rel=1e-8)
    assert r["p"] == pytest.approx(3.494349995e-18, rel=1e-6)
    assert r["low"] == pytest.approx(0.9821202962, rel=1e-8)
    assert r["high"] == pytest.approx(0.9973091542, rel=1e-8)


def test_pearson_negative():
    r = _cr().correlate(_s(X, "x"), _s(W, "w"))
    assert r["test"] == "Pearson r"
    assert r["r"] == pytest.approx(-0.4172985205, rel=1e-8)
    assert r["p"] == pytest.approx(0.06715931239, rel=1e-8)
    assert r["low"] == pytest.approx(-0.7257921522, rel=1e-8)
    assert r["high"] == pytest.approx(0.03093477899, rel=1e-7)


def test_spearman_for_codes_with_fieller_ci():
    r = _cr().correlate(pd.Series(CODES, name="grade"), _s(X, "x"))
    assert r["test"] == "Spearman rho"
    assert "grade is whole-number codes" in r["why"]
    assert r["r"] == pytest.approx(0.09115298902, rel=1e-8)
    assert r["p"] == pytest.approx(0.7023147998, rel=1e-8)
    assert r["low"] == pytest.approx(-0.3782427973, rel=1e-8)
    assert r["high"] == pytest.approx(0.523261829, rel=1e-8)


def test_spearman_when_not_normal():
    r = _cr().correlate(_s([v + 0.5 for v in SKEW], "crp"), _s(X, "x"))
    assert r["test"] == "Spearman rho"
    assert "crp does not look normal" in r["why"]
    assert r["r"] == pytest.approx(0.4367081119, rel=1e-8)


# --- rows and refusals -------------------------------------------------------------

def test_pairs_with_a_missing_value_are_left_out():
    x = pd.Series([None] + X[1:], name="x", dtype=float)
    y = pd.Series([Y[0], None] + Y[2:], name="y", dtype=float)
    r = _cr().correlate(x, y)
    assert (r["n_used"], r["n_left"]) == (18, 2)
    assert "Pairs used: 18 of 20 (2 left out: a value missing)" in "\n".join(r["lines"])


def test_fewer_than_five_pairs_stops():
    cr = _cr()
    with pytest.raises(cr.CompareError, match="at least 5 pairs"):
        cr.correlate(_s([1.5, 2.5, 3.5, 4.5], "a"), _s([2.1, 2.9, 4.2, 4.8], "b"))


def test_constant_column_stops():
    cr = _cr()
    with pytest.raises(cr.CompareError, match="same value in every pair"):
        cr.correlate(_s([3.0] * 6, "dose"), _s([1.1, 2.3, 3.2, 4.8, 5.1, 6.7], "b"))


def test_text_column_refused():
    cr = _cr()
    with pytest.raises(cr.CompareError, match="must be numeric"):
        cr.correlate(pd.Series(list("abcdef"), name="ward"), _s([1.1, 2.3, 3.2, 4.8, 5.1, 6.7], "b"))


def test_true_false_column_refused():
    cr = _cr()
    with pytest.raises(cr.CompareError, match="true/false"):
        cr.correlate(pd.Series([True, False] * 3, name="smoker"),
                     _s([1.1, 2.3, 3.2, 4.8, 5.1, 6.7], "b"))


def test_perfect_line_has_no_ci():
    r = _cr().correlate(_s(X, "x"), _s([2 * v + 1 for v in X], "x2"))
    assert r["ci"] is None
    assert "95% CI not available" in "\n".join(r["lines"])


def test_lines_show_test_reason_and_result():
    text = "\n".join(_cr().correlate(_s(X, "x"), _s(Y, "y"))["lines"])
    assert "Correlation: x and y" in text
    assert "Test: Pearson r - both columns continuous" in text
    assert "Result: r = 0.993, 95% CI 0.982 to 0.997 (Fisher z), p < 0.001" in text


# --- the analysis menu in run() -------------------------------------------------------

def _csv():
    return "x,y\n" + "\n".join(f"{a},{b}" for a, b in zip(X, Y)) + "\n"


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


def test_menu_prompt_offers_correlation(tmp_path):
    _, asked, _ = _run_cli(tmp_path, _csv(), ["0"])
    assert "3 = Correlation" in asked[0]


def test_menu_runs_a_correlation_and_logs_it(tmp_path):
    out, asked, log = _run_cli(tmp_path, _csv(), ["3", "1", "2", "0"])
    assert "Test: Pearson r" in out and "Test: Pearson r" in log
    assert sum(p.startswith("Analysis") for p in asked) == 2


def test_menu_correlation_same_column_refused(tmp_path):
    out, _, _ = _run_cli(tmp_path, _csv(), ["3", "1", "1", "0"])
    assert "The two columns must be different." in out


def test_menu_shows_why_a_correlation_was_not_run(tmp_path):
    out, _, _ = _run_cli(tmp_path, PRIV, ["3", "1", "2", "0"])
    assert "Correlation not run" in out and "must be numeric" in out


def test_menu_correlation_never_shows_a_single_cell(tmp_path):
    out, _, log = _run_cli(tmp_path, PRIV, ["3", "2", "3", "0"])
    assert "Correlation: weight and height" in out and "Result:" in out
    for secret in ("Zebedee", "123.456"):
        assert secret not in out and secret not in log


def test_end_message_names_the_report_files(tmp_path):
    out, _, _ = _run_cli(tmp_path, _csv(), ["0"])
    assert "The report files (.html, .md, .docx) come in the next update." in out


# --- readme -------------------------------------------------------------------------

def test_readme_describes_the_correlation():
    flat = " ".join(README.read_text(encoding="utf-8").split())
    for s in ("3.9 Correlation", "Pearson r", "Spearman rho", "Fisher z", "1.06",
              "at least 5 pairs"):
        assert s in flat, s
