"""Tests for PR #175 (Session 53): safer ranges, group prompt."""
import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "SOURCE_CODE"))
from pipelines.data_analysis import column_prompts as cp  # noqa: E402
from pipelines.data_analysis import menu_extra as mx  # noqa: E402

MENU = "Analysis (1 = Comparison, 2 = Effect size, 3 = Correlation, 4 = Random forest, 5 = Trial tables, Enter or 0 = stop): "
OUT = "Outcome column number: "
GRP = "Group column number (categorical): "


class Fake:
    def __init__(self, answers):
        self.answers, self.prompts = list(answers), []

    def __call__(self, prompt=""):
        self.prompts.append(prompt)
        return self.answers.pop(0) if self.answers else "0"


@pytest.fixture(autouse=True)
def _force(monkeypatch):
    monkeypatch.setattr(cp, "FORCE", True)
    monkeypatch.setitem(mx.STATE, "source", None)


def _df():
    return pd.DataFrame({"diagnosis": ["Benign", "Malignant"] * 10,
                         "radius_mean": [10.5 + i * 0.37 for i in range(20)],
                         "area_worst": [500.25 + i * 13.1 for i in range(20)]})


def test_reversed_range_refused():
    df, msgs = pd.DataFrame({"age": [15.0, 16.0, 17.0, 18.0, 30.0]}), []
    mx.run_ranges(df, Fake(["age, 23, 20", ""]), [], echo=msgs.append)
    assert any("higher than highest" in m for m in msgs)
    assert df["age"].isna().sum() == 0


def test_large_share_needs_yes():
    df, msgs = pd.DataFrame({"age": [15.0, 16.0, 17.0, 18.0, 30.0]}), []
    mx.run_ranges(df, Fake(["age, 20, 23", "", ""]), [], echo=msgs.append)
    assert df["age"].isna().sum() == 0 and "Not applied." in msgs
    mx.run_ranges(df, Fake(["age, 20, 23", "y", ""]), [], echo=msgs.append)
    assert df["age"].isna().sum() == 5


def test_text_columns_suggested_before_counts():
    df = pd.DataFrame({"counts": [0, 1, 2, 3] * 5, "radius": [1.5 + i * 0.3 for i in range(20)],
                       "diagnosis": ["B", "M"] * 10})
    msgs = []
    ask = cp.wrap(Fake(["1", "2", "", "3"]), df, echo=msgs.append)
    ask(MENU)
    ask(OUT)
    assert ask(GRP) == "3"
    assert any("Type a group column" in m for m in msgs)


def test_column_added_in_session_is_default():
    df = _df()
    fake = Fake(["1", "2", ""])
    ask = cp.wrap(fake, df)
    df["cluster_k2"] = ["C1"] * 10 + ["C2"] * 10
    ask(MENU)
    ask(OUT)
    assert ask(GRP) == "4"
    assert "[Enter = #4 cluster_k2]" in fake.prompts[-1]


def test_menu_comparison_with_column_added_in_session(capsys):
    """PR #175: a column added while the menu runs (as Clustering does) is accepted by Comparison."""
    from pipelines.data_analysis import cli
    df = _df()

    class Adder(Fake):
        def __call__(self, prompt=""):
            if "Analysis (1 = Comparison" in str(prompt) and "cluster_k2" not in df.columns:
                df["cluster_k2"] = ["C1"] * 10 + ["C2"] * 10
            return super().__call__(prompt)

    fake = Adder(["1", "2", "", "0"])
    res = cli.analysis_menu(**{"df": df, "input_fn": fake})
    out = capsys.readouterr().out + str(res)
    assert any("[Enter = #4 cluster_k2]" in str(p) for p in fake.prompts)
    assert "cluster_k2" in out and "not run" not in out and "Not a valid" not in out
