import sys
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "SOURCE_CODE"))
import pytest
from pipelines.data_analysis import mixed, study, trial

import numpy as np
import pandas as pd


def _trial_df(n=160, effect=5.0, seed=3, visits=("wk16", "wk26", "wk52")):
    rng = np.random.default_rng(seed)
    g = np.array([1, 0] * (n // 2))
    subj = rng.normal(0, 4, n)
    base = rng.normal(50, 8, n)
    d = {"Group_x_arm": g, "wk0_score": base}
    for v in visits:
        d[f"{v}_score"] = 0.6 * base + subj + effect * g + rng.normal(0, 3, n)
    return pd.DataFrame(d)


def _run(df, visits=("wk16", "wk26", "wk52")):
    codes = df["Group_x_arm"].map(lambda v: str(int(v)))
    return mixed.mixed_table(df, codes, "1", "0", "wk0", list(visits),
                             [{"suffix": "score", "label": "Score"}], {"1": "Group 1", "0": "Group 0"})


def test_mixed_recovers_effect():
    pytest.importorskip("statsmodels")
    rows, lines = _run(_trial_df())
    assert len([r for r in rows if r["Outcome"] == "Score"]) == 4
    avg = [r for r in rows if r["Visit"] == mixed.AVERAGE][0]
    assert 3.5 < float(avg["Mixed diff (95% CI)"].split()[0]) < 6.5
    assert float(avg["Mixed p"]) < 0.05
    assert any(l.startswith("  Score: average") for l in lines)


def test_mixed_keeps_patients_with_missing_visits():
    pytest.importorskip("statsmodels")
    df = _trial_df()
    df.loc[:19, "wk52_score"] = np.nan
    rows, _ = _run(df)
    avg = [r for r in rows if r["Visit"] == mixed.AVERAGE][0]
    assert avg["Patients"] == 160 and avg["Observations"] == 160 * 3 - 20


def test_mixed_one_followup_not_run():
    rows, lines = _run(_trial_df(visits=("wk16",)), visits=("wk16",))
    assert rows == [] and any("not run" in l for l in lines)


def test_mixed_without_statsmodels(monkeypatch):
    def boom():
        raise ImportError("no statsmodels")
    monkeypatch.setattr(mixed, "_load", boom)
    rows, lines = _run(_trial_df())
    assert rows == [] and any("statsmodels is not installed" in l for l in lines)


def test_trial_tables_has_table4(tmp_path):
    pytest.importorskip("statsmodels")
    openpyxl = pytest.importorskip("openpyxl")
    df = _trial_df()
    cfg = {"group": "Group_x_arm", "arms": {"1": "A", "0": "B"}, "baseline": "wk0",
           "followups": ["wk16", "wk26", "wk52"], "outcomes": [{"suffix": "score", "label": "Score"}],
           "baseline_variables": []}
    res = trial.trial_tables(df, "Group_x_arm", out_dir=tmp_path, cfg=cfg)
    assert res["table4"] and any(l.startswith("Table 4") for l in res["lines"])
    assert "Table4_mixed_model" in openpyxl.load_workbook(tmp_path / "trial_tables.xlsx").sheetnames


def test_clean_names():
    df = pd.DataFrame({"wk0_injdate\u200b\u200b": [1], "a\u00a0b ": [2], "ok": [3]})
    msgs = []
    study.clean_names(df, msgs.append)
    assert list(df.columns) == ["wk0_injdate", "a b", "ok"] and msgs


def test_group_prompt_shows_default():
    df = _trial_df()
    study._STATE.clear()
    study._STATE.update(cfg={"group": "Group_x_arm"}, df=df)
    seen = []
    ask = study.name_aware(lambda p: seen.append(p) or "", df)
    try:
        assert ask("Group column number: ") == "1"
        assert "Enter = #1 Group_x_arm" in seen[0]
    finally:
        study._STATE.clear()
