import sys
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "SOURCE_CODE"))
import pytest
from pipelines.data_analysis import study, trial
from pipelines.data_analysis.compare import CompareError

import numpy as np
import pandas as pd


def _df():
    rng = np.random.default_rng(1)
    n = 40
    g = [1, 0] * (n // 2)
    d = {"Case_id": range(n), "Arm_random": g, "Sex": [1, 0, 0, 1] * (n // 4), "Age": rng.integers(20, 60, n)}
    for v, shift in (("V0", 0), ("V1", 3), ("V2", 5)):
        d[f"{v}_score"] = rng.normal(50, 10, n) + np.array([shift * x for x in g])
        d[f"{v}_pain"] = rng.normal(5, 2, n)
    return pd.DataFrame(d)


def test_detect_generic():
    cfg = study.detect(_df())
    assert cfg["group"] == "Arm_random"
    assert cfg["baseline"] == "V0" and cfg["followups"] == ["V1", "V2"]
    assert {o["suffix"] for o in cfg["outcomes"]} == {"score", "pain"}
    assert cfg["arms"] == {"1": "Group 1", "0": "Group 0"} and cfg["arms_confirmed"] is False


def test_setup_saves_and_reuses(tmp_path):
    src = tmp_path / "d.xlsx"
    study.setup(_df(), tmp_path, source=src, say=lambda *_: None)
    p = tmp_path / "d.study.json"
    assert p.exists()
    p.write_text(p.read_text(encoding="utf-8").replace('"Group 1"', '"Drug"'), encoding="utf-8")
    msgs = []
    study.setup(_df(), tmp_path, source=src, say=msgs.append)
    assert study.current()["arms"]["1"] == "Drug"
    assert any("settings: d.study.json" in m for m in msgs)


def test_bad_settings_not_overwritten(tmp_path):
    p = tmp_path / "d.study.json"
    p.write_text("{bad", encoding="utf-8")
    study.setup(_df(), tmp_path, source=tmp_path / "d.xlsx", say=lambda *_: None)
    assert p.read_text(encoding="utf-8") == "{bad"
    assert study.current()["group"] == "Arm_random"


def test_name_aware_prompts():
    df = _df()
    study._STATE.clear()
    study._STATE.update(cfg={"group": "Arm_random"}, df=df)
    answers = iter(["", "pain", "V1_score", "7"])
    ask = study.name_aware(lambda p: next(answers), df)
    assert ask("Group column #: ") == "2"
    assert ask("Outcome column #: ") == str(study.column_number(df, "V1_score"))
    assert ask("Outcome column #: ") == "7"


def test_trial_generic_runs(tmp_path):
    df = _df()
    cfg = study.detect(df)
    res = trial.trial_tables(df, "Arm_random", out_dir=tmp_path, cfg=cfg)
    assert any("Table 3" in l for l in res["lines"])
    assert (tmp_path / "trial_tables.xlsx").exists()


def test_trial_needs_two_groups():
    df = _df()
    df["Arm_random"] = 1
    with pytest.raises(CompareError):
        trial.trial_tables(df, "Arm_random", cfg=study.detect(_df()))
