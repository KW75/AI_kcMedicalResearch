"""Tests for the easier Comparison / Effect size column prompts (Session 53, PR #170)."""
import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "SOURCE_CODE"))
from pipelines.data_analysis import column_prompts as cp  # noqa: E402

MENU = "Analysis (1 = Comparison, 2 = Effect size, 3 = Correlation, 4 = Random forest, 5 = Trial tables, Enter or 0 = stop): "
OUT = "Outcome column number: "
GRP = "Group column number (categorical): "


def _df():
    return pd.DataFrame({"diagnosis": ["Benign", "Malignant"] * 10,
                         "radius_mean": [10.5 + i * 0.37 for i in range(20)],
                         "area_worst": [500.25 + i * 13.1 for i in range(20)]})


class Fake:
    def __init__(self, answers):
        self.answers, self.prompts = list(answers), []

    def __call__(self, prompt=""):
        self.prompts.append(prompt)
        return self.answers.pop(0) if self.answers else "0"


@pytest.fixture(autouse=True)
def _force(monkeypatch):
    monkeypatch.setattr(cp, "FORCE", True)


def _wrap(answers):
    fake, msgs = Fake(answers), []
    return cp.wrap(fake, _df(), echo=msgs.append), fake, msgs


def test_kind():
    assert cp.kind(pd.Series([1.5, 2.25])) == "continuous"
    assert cp.kind(pd.Series([0, 1, 1, 0])) == "categorical"
    assert cp.kind(pd.Series(["a", "b"])) == "categorical"
    assert cp.kind(pd.Series(range(50))) == "continuous"
    assert cp.kind(pd.Series(["80", "90.5"])) == "continuous"


def test_group_enter_default_and_outcome_hint():
    ask, fake, _ = _wrap(["1", "2", ""])
    assert ask(MENU) == "1"
    assert ask(OUT) == "2"
    assert "e.g. #2 radius_mean" in fake.prompts[1]
    assert ask(GRP) == "1"
    assert "[Enter = #1 diagnosis]" in fake.prompts[-1]


def test_category_typed_as_outcome_offers_swap():
    ask, fake, _ = _wrap(["1", "1", "", "3", ""])
    ask(MENU)
    assert ask(OUT) == "3"
    assert "is a category column" in fake.prompts[2]
    assert ask(GRP) == "1"


def test_keep_category_as_outcome():
    ask, _, _ = _wrap(["2", "1", "n"])
    ask(MENU)
    assert ask(OUT) == "1"


def test_measurement_typed_as_group_is_asked_again():
    ask, _, msgs = _wrap(["1", "2", "3", "1"])
    ask(MENU)
    ask(OUT)
    assert ask(GRP) == "1"
    assert "is a measurement, not a group" in msgs[0]


def test_forest_and_trial_prompts_unchanged():
    ask, fake, _ = _wrap(["4", "1"])
    ask(MENU)
    assert ask(OUT) == "1" and fake.prompts[1] == OUT
    ask, fake, _ = _wrap(["5", ""])
    ask(MENU)
    assert ask(GRP) == "" and fake.prompts[1] == GRP


def test_column_name_accepted():
    ask, _, _ = _wrap(["1", "area_worst", ""])
    ask(MENU)
    assert ask(OUT) == "area_worst"
    assert ask(GRP) == "1"


def test_inactive_in_old_tests(monkeypatch):
    monkeypatch.setattr(cp, "FORCE", False)
    fake = Fake([])
    assert cp.wrap(fake, _df()) is fake


def test_menu_uses_easier_prompts(capsys):
    """PR #170 hook at the top of cli.analysis_menu."""
    from pipelines.data_analysis import cli
    fake = Fake(["1", "1", "", "2", "", "0"])
    res = cli.analysis_menu(**{"df": _df(), "input_fn": fake})
    assert any("is a category column" in p for p in fake.prompts)
    assert any("[Enter = #1 diagnosis]" in p for p in fake.prompts)
    out = capsys.readouterr().out + str(res)
    assert "radius_mean" in out
