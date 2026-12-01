import sys
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "SOURCE_CODE"))
import json
import pytest
from pipelines.data_analysis import flow, study, trial

import numpy as np
import pandas as pd


def _df(n=60, seed=5):
    rng = np.random.default_rng(seed)
    g = np.array([1, 0] * (n // 2))
    base = rng.normal(50, 8, n)
    d = {"Arm_random": g, "Withdraw": [1] * 6 + [0] * (n - 6),
         "Group_Participants": np.where(g == 1, 1, rng.integers(0, 2, n)), "wk0_score": base}
    for v in ("wk16", "wk26"):
        y = 0.6 * base + 3 * g + rng.normal(0, 3, n)
        y[:5] = np.nan
        d[f"{v}_score"] = y
    return pd.DataFrame(d)


def _cfg(**kw):
    cfg = {"group": "Arm_random", "arms": {"1": "A", "0": "B"}, "baseline": "wk0", "followups": ["wk16", "wk26"],
           "outcomes": [{"suffix": "score", "label": "Score"}], "baseline_variables": [],
           "withdraw": {"column": "Withdraw", "value": "1", "confirmed": False},
           "blinding_guess": {"column": "Group_Participants", "confirmed": False}}
    cfg.update(kw)
    return cfg


def test_extras_detects_columns():
    ex = study.extras(_df(), "Arm_random")
    assert ex["withdraw"]["column"] == "Withdraw" and ex["withdraw"]["value"] == "1"
    assert ex["per_protocol"]["enabled"] is False
    assert ex["blinding_guess"]["column"] == "Group_Participants"


def test_setup_adds_extras_to_old_file(tmp_path):
    p = tmp_path / "d.study.json"
    p.write_text(json.dumps({"group": "Arm_random", "baseline": "wk0", "followups": ["wk16"], "outcomes": []}),
                 encoding="utf-8")
    msgs = []
    try:
        study.setup(_df(), tmp_path, source=tmp_path / "d.xlsx", say=msgs.append)
        saved = json.loads(p.read_text(encoding="utf-8"))
        assert saved["withdraw"]["column"] == "Withdraw" and saved["group"] == "Arm_random"
        assert any("added to d.study.json" in m for m in msgs)
    finally:
        study._STATE.clear()


def test_flow_and_blinding(tmp_path):
    openpyxl = pytest.importorskip("openpyxl")
    res = trial.trial_tables(_df(), "Arm_random", out_dir=tmp_path, cfg=_cfg())
    steps = {r["Step"]: r for r in res["flow"]}
    assert steps["Randomised"]["Total"] == 60
    w = [r for r in res["flow"] if r["Step"].startswith("Withdrew (")][0]
    assert w["Total"] == 6 and w["Group 1 (A)"] == 3
    late = [r for r in res["flow"] if r["Step"].startswith("Withdrew but")][0]
    assert late["Total"] == 1
    assert steps["Seen at wk16 (any outcome recorded)"]["Total"] == 55
    a = [r for r in res["blinding"] if r["Arm"] == "Group 1 (A)"][0]
    assert a["Guessed own arm"] == 30 and a["Bang blinding index (95% CI)"].startswith("1.00")
    assert any(l.startswith("Participant flow") for l in res["lines"])
    sheets = openpyxl.load_workbook(tmp_path / "trial_tables.xlsx").sheetnames
    assert "Flow" in sheets and "Blinding" in sheets


def test_per_protocol_enabled():
    cfg = _cfg(per_protocol={"enabled": True, "exclude_column": "Withdraw", "exclude_value": "1"})
    res = trial.trial_tables(_df(), "Arm_random", cfg=cfg)
    assert res["per_protocol"][0].startswith("Per-protocol sensitivity (excluding Withdraw = 1: 6 patient(s))")
    assert any(l.startswith("Per-protocol") for l in res["lines"])


def test_per_protocol_off_by_default():
    cfg = _cfg(per_protocol={"enabled": False, "exclude_column": "Withdraw", "exclude_value": "1"})
    res = trial.trial_tables(_df(), "Arm_random", cfg=cfg)
    assert res["per_protocol"] == []
    assert flow.md_lines(res["flow"], res["blinding"], [])[0].startswith("## Participant flow")


def test_wpad_wide_characters():
    from pipelines.data_analysis import table
    assert table._wpad("\u6ce8\u5c04ab", 8) == "\u6ce8\u5c04ab  "
    assert table._wpad(12, 4) == "12  "
