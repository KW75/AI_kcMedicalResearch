"""Session 53 B6: data_analysis Random forest (forest.py, menu 4).

Pinned:
- Categorical outcome -> classifier (accuracy, balanced accuracy, ROC AUC for
  2 values); continuous -> regressor (R-squared, RMSE); 5-fold CV.
- Permutation importance on held-out rows; a column built to drive the outcome
  ranks first and well above noise columns.
- Predictors: continuous, codes, true/false, text with <= 10 values (one 0/1
  column per value); dates, empty, constant, text > 10 values and all-different
  whole numbers (IDs) are left out with the reason.
- At least 30 rows; each outcome value at least 5 rows.
- Rules and rankings are tested, not exact numbers (base requirements allow a
  newer scikit-learn). Tests use 50 trees and 3 shuffles for speed.
- scikit-learn 1.9.1 pinned in requirements-local.txt, floor in base.
- No cell value is printed.
"""
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

import main

ROOT = Path(main.__file__).resolve().parents[1]
README = ROOT / "Readme" / "readme_data_analysis_pipeline.txt"
NOW = datetime(2026, 11, 28, 9, 30, 0)
COLS = ["signal", "noise1", "noise2", "code", "ward"]


def _f():
    from pipelines.data_analysis import forest
    return forest


def _cli():
    from pipelines.data_analysis import cli
    return cli


@pytest.fixture(autouse=True)
def _fast(monkeypatch):
    f = _f()
    monkeypatch.setattr(f, "N_TREES", 50)
    monkeypatch.setattr(f, "REPEATS", 3)
    monkeypatch.setattr(f, "N_JOBS", 1)


def _data(n=120):
    rs = np.random.RandomState(0)
    signal = rs.normal(0, 1, n)
    noise1 = rs.normal(0, 1, n)
    noise2 = rs.uniform(0, 10, n)
    code = rs.randint(0, 4, n)
    ward = np.array(["A", "B", "C"])[rs.randint(0, 3, n)]
    e1, e2, e3 = rs.normal(0, 1, n), rs.normal(0, 1, n), rs.normal(0, 1, n)
    return pd.DataFrame({"signal": signal, "noise1": noise1, "noise2": noise2,
                         "code": code, "ward": ward,
                         "y_bin": (signal + 0.5 * e1 > 0).astype(int),
                         "y_3": np.digitize(signal + 0.5 * e2, [-0.5, 0.5]),
                         "y_cont": 3 * signal + 0.5 * code + e3})


def _df(outcome, extra=None):
    d = _data()
    df = d[COLS].copy()
    for k, v in (extra or {}).items():
        df[k] = v
    df[outcome] = d[outcome]
    return df, df.shape[1] - 1


# --- models and rankings ---------------------------------------------------------------

def test_classifier_signal_ranks_first():
    r = _f().forest(*_df("y_bin"))
    assert r["model"] == "classifier"
    assert r["ranking"][0] == "signal"
    sig = r["importance"]["signal"][0]
    others = [m for k, (m, _) in r["importance"].items() if k != "signal"]
    assert sig > 0.15 and sig > 3 * max(others)


def test_two_values_score_accuracy_balanced_and_auc():
    r = _f().forest(*_df("y_bin"))
    assert set(r["scores"]) == {"Accuracy", "Balanced accuracy", "ROC AUC"}
    assert r["scores"]["ROC AUC"][0] > 0.75
    assert r["scores"]["Accuracy"][0] > 0.65


def test_three_values_have_no_auc():
    r = _f().forest(*_df("y_3"))
    assert set(r["scores"]) == {"Accuracy", "Balanced accuracy"}
    assert r["ranking"][0] == "signal"


def test_regressor_for_continuous_outcome():
    r = _f().forest(*_df("y_cont"))
    assert r["model"] == "regressor"
    assert set(r["scores"]) == {"R-squared", "RMSE"}
    assert r["scores"]["R-squared"][0] > 0.6
    assert r["ranking"][0] == "signal"


def test_text_column_becomes_one_column_per_value():
    r = _f().forest(*_df("y_bin"))
    for name in ("ward = A", "ward = B", "ward = C"):
        assert name in r["importance"]


def test_same_table_same_result():
    f = _f()
    a, b = f.forest(*_df("y_bin")), f.forest(*_df("y_bin"))
    assert a["scores"] == b["scores"] and a["importance"] == b["importance"]


# --- predictors and rows -----------------------------------------------------------

def test_left_out_columns_with_reasons():
    extra = {"visit": pd.date_range("2026-01-01", periods=120, freq="D"),
             "empty": [np.nan] * 120, "const": [1.5] * 120,
             "pid": list(range(1001, 1121)), "name": [f"P{i:03d}" for i in range(120)]}
    r = _f().forest(*_df("y_bin", extra))
    left = r["left"]
    assert "date" in left["visit"]
    assert left["empty"] == "no values"
    assert left["const"] == "same value in every row"
    assert "an ID?" in left["pid"]
    assert "text with 120 values" in left["name"]
    assert not set(extra) & set(r["used"])


def test_true_false_predictor_is_used():
    smoker = np.random.RandomState(2).rand(120) > 0.5
    r = _f().forest(*_df("y_bin", {"smoker": smoker}))
    assert "smoker" in r["used"] and "smoker" in r["importance"]


def test_rows_with_a_missing_value_are_left_out():
    df, i = _df("y_bin")
    df.loc[:4, "noise1"] = np.nan
    r = _f().forest(df, i)
    assert (r["n_used"], r["n_left"]) == (115, 5)
    assert "Rows used: 115 of 120 (5 left out" in "\n".join(r["lines"])


def test_fewer_than_30_rows_stops():
    f = _f()
    df, i = _df("y_bin")
    with pytest.raises(f.CompareError, match="at least 30"):
        f.forest(df.head(25), i)


def test_rare_outcome_value_stops():
    f = _f()
    df, i = _df("y_bin")
    y = np.zeros(120, dtype=int)
    y[:3] = 1
    df["y_bin"] = y
    with pytest.raises(f.CompareError, match="at least 5 rows"):
        f.forest(df, i)


def test_text_outcome_with_many_values_refused():
    f = _f()
    df, _ = _df("y_bin")
    df["name"] = [f"P{i:03d}" for i in range(120)]
    with pytest.raises(f.CompareError, match="at most 10"):
        f.forest(df, df.columns.get_loc("name"))


def test_date_outcome_refused():
    f = _f()
    df, _ = _df("y_bin")
    df["visit"] = pd.date_range("2026-01-01", periods=120, freq="D")
    with pytest.raises(f.CompareError, match="must be continuous or categorical"):
        f.forest(df, df.columns.get_loc("visit"))


# --- printed lines ----------------------------------------------------------------

def test_lines_show_scores_and_importance():
    text = "\n".join(_f().forest(*_df("y_bin"))["lines"])
    for s in ("Random forest: y_bin", "Cross-validation (5-fold, stratified)", "ROC AUC:",
              "Share of the commonest value", "Permutation importance"):
        assert s in text, s


def test_only_top_ten_printed():
    rs = np.random.RandomState(1)
    extra = {f"z{k:02d}": rs.normal(0, 1, 120) for k in range(1, 13)}
    r = _f().forest(*_df("y_bin", extra))
    assert len(r["ranking"]) == 19
    assert "top 10 of 19" in "\n".join(r["lines"])


# --- the analysis menu in run() -------------------------------------------------------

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


def test_menu_prompt_offers_random_forest(tmp_path):
    df, _ = _df("y_bin")
    _, asked, _ = _run_cli(tmp_path, df.to_csv(index=False), ["0"])
    assert "4 = Random forest" in asked[0]


def test_menu_runs_a_random_forest_and_logs_it(tmp_path):
    df, _ = _df("y_bin")
    out, asked, log = _run_cli(tmp_path, df.to_csv(index=False), ["4", "6", "0"])
    assert "Random forest: y_bin" in out and "Random forest: y_bin" in log
    assert sum(p.startswith("Analysis") for p in asked) == 2


def test_menu_random_forest_never_shows_a_single_cell(tmp_path):
    df, _ = _df("y_bin")
    df.insert(0, "name", ["Zebedee Quill"] + [f"Person {i}" for i in range(1, 120)])
    df.loc[0, "signal"] = 123.456
    out, _, log = _run_cli(tmp_path, df.to_csv(index=False), ["4", "7", "0"])
    assert "Random forest: y_bin" in out
    for secret in ("Zebedee", "123.456"):
        assert secret not in out and secret not in log


# --- pins and readme -------------------------------------------------------------

def test_scikit_learn_pinned():
    local = (ROOT / "requirements-local.txt").read_text(encoding="utf-8").split()
    base = (ROOT / "requirements-base.txt").read_text(encoding="utf-8").split()
    for pin in ("scikit-learn==1.9.1", "joblib==1.6.0", "threadpoolctl==3.8.0",
                "cloudpickle==3.1.3", "narwhals==2.29.0"):
        assert pin in local, pin
    assert "scikit-learn>=1.9.1" in base


def test_readme_describes_the_random_forest():
    flat = " ".join(README.read_text(encoding="utf-8").split())
    for s in ("3.10 Random forest", "permutation importance", "5-fold cross-validation",
              "500 trees", "macOS 12+", "at least 30 rows"):
        assert s in flat, s
