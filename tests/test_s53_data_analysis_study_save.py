"""PR #171: a .study.json is only written when something trial-like was found."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "SOURCE_CODE"))
from pipelines.data_analysis import study  # noqa: E402


def test_nothing_found_not_saved():
    f = study._pr171_worth_saving
    assert f({"group": None, "outcomes": [], "baseline": None, "followups": [], "baseline_variables": []}) is False
    assert f({"group": {"column": None, "labels": {}}, "visits": {"baseline": None, "followups": []},
              "arms_confirmed": False}) is False


def test_trial_found_saved():
    f = study._pr171_worth_saving
    assert f({"group": "Group_random_wk52", "outcomes": []}) is True
    assert f({"group": None, "followups": ["wk16"]}) is True
    assert f({"something_else": 1}) is True


def test_guard_in_study_py():
    src = Path(study.__file__).read_text(encoding="utf-8")
    assert "_pr171_save" in src and "_pr171_worth_saving(cfg)" in src
