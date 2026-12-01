import sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "SOURCE_CODE"))
from pipelines.data_analysis import cli, trial  # noqa: E402


def _df(n=60, effect=3.0, seed=1, group="Group_random_wk52"):
    rng = np.random.default_rng(seed)
    g = np.array([0, 1] * (n // 2))
    base = rng.normal(15, 4, n)
    return pd.DataFrame({"Case_id": range(1, n + 1), "age": rng.integers(20, 70, n),
                         "Sex": rng.integers(0, 2, n), "wk0_CAIT_total": base,
                         "wk16_CAIT_total": 8 + 0.5 * base + effect * g + rng.normal(0, 1, n),
                         group: g})


def test_welch_p_matches_scipy():
    rng = np.random.default_rng(2)
    a, b = rng.normal(5, 2, 30), rng.normal(4, 3, 25)
    d, lo, hi, p = trial.welch(a, b)
    assert abs(p - stats.ttest_ind(a, b, equal_var=False).pvalue) < 1e-10
    assert lo < d < hi


def test_ancova_recovers_effect():
    df = _df()
    d, lo, hi, p, n = trial.ancova(df["wk16_CAIT_total"], df["Group_random_wk52"], df["wk0_CAIT_total"])
    assert abs(d - 3) < 1 and lo < d < hi and p < 0.001 and n == 60


def test_three_groups_refused():
    df = _df()
    df["arm"] = [0, 1, 2] * 20
    try:
        trial.trial_tables(df, list(df.columns).index("arm"))
        assert False
    except trial.TrialError as e:
        assert "exactly 2 groups" in str(e)


def test_tables_and_files(tmp_path):
    df = _df()
    res = trial.trial_tables(df, list(df.columns).index("Group_random_wk52"), out_dir=tmp_path)
    assert (tmp_path / "trial_tables.xlsx").is_file() and (tmp_path / "trial_tables.md").is_file()
    assert len(res["table2"]) == 1 and len(res["table3"]) == 1
    assert res["table3"][0]["Direction"] == "higher in Group 1 (Prolotherapy, assumed)"
    assert any("NOT adjusted for multiple comparisons" in l for l in res["lines"])
    assert any("assumed by the study team" in l for l in res["lines"])
    assert any(r["Characteristic"].startswith("Age") for r in res["table1"])


def test_other_group_column_has_codes_only():
    df = _df(group="arm")
    res = trial.trial_tables(df, list(df.columns).index("arm"))
    assert res["table3"][0]["Direction"] == "higher in Group 1"
    assert any(l.startswith("Group codes only") for l in res["lines"])


def test_menu_option_5(tmp_path):
    df = _df()
    answers = iter(["5", str(list(df.columns).index("Group_random_wk52") + 1), "0"])
    said = []
    blocks = cli.analysis_menu(df, input_fn=lambda p: next(answers), say=said.append, out_dir=tmp_path)
    assert blocks and blocks[0][0] == "Trial tables"
    assert (tmp_path / "trial_tables.xlsx").is_file()


def test_cli_logs_coding_lines():
    t = (Path(__file__).resolve().parents[1] / "SOURCE_CODE/pipelines/data_analysis/cli.py").read_text(encoding="utf-8")
    assert "say=show, source=_Path(" in t and "5 = Trial tables" in t
