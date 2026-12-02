"""PR #179: analysis menu 8 = Possible causes."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "SOURCE_CODE"))
from pipelines.data_analysis import causes, cli  # noqa: E402


@pytest.fixture(autouse=True)
def _fast(monkeypatch):
    monkeypatch.setattr(causes, "N_TREES", 30)


def _inputs(answers, seen=None):
    it = iter(answers)

    def f(prompt=""):
        if seen is not None:
            seen.append(prompt)
        try:
            return next(it)
        except StopIteration:
            raise AssertionError(f"unexpected question: {prompt}")
    return f


def _df(n=700):
    rng = np.random.default_rng(0)
    days = pd.date_range("2015-11-13", periods=14, freq="D")
    day = days[np.arange(n) % 14]
    y = rng.random(n) < 0.3
    y[day < pd.Timestamp("2015-11-20")] = False
    return pd.DataFrame({
        "ID": np.arange(1, n + 1),
        "NumComplains": y.astype(int),
        "hour_id": [f"{d.month}/{d.day}/{d.year} {h}:00" for d, h in zip(day, np.arange(n) % 24)],
        "LCID": [f"{100 + i % 40}A{i % 7}" for i in range(n)],
        "x_drop": rng.normal(0, 1, n) + 2.5 * y,
        "z_noise": rng.normal(0, 1, n),
        "const": 0.0,
    })


def test_suggest_reasons():
    r = dict(causes.suggest(_df(), "NumComplains"))
    assert r == {"ID": "ID", "hour_id": "date/time", "LCID": "code", "const": "one value"}


def test_resolve():
    df = _df(50)
    assert causes._resolve(df, "#2") == "NumComplains"
    assert causes._resolve(df, "x_DROP") == "x_drop"
    assert causes._resolve(df, "99") is None


def test_run_yes_no():
    lines = causes.run(_df(), _inputs(["NumComplains", "", "", ""]), say=lambda s: None)
    text = "\n".join(lines)
    assert "Top" in text and "possible causes of NumComplains" in text
    assert "1. x_drop - higher when NumComplains = 1" in text
    assert "(only days that have both answers)" in text
    assert "whole LCID values kept out of training" in text
    assert causes.CAUTION in lines


def test_run_measurement():
    rng = np.random.default_rng(1)
    x = rng.normal(0, 1, 300)
    df = pd.DataFrame({"x": x, "z": rng.normal(0, 1, 300), "drop": 2 * x + rng.normal(0, 0.5, 300)})
    lines = causes.run(df, _inputs(["drop", ""]), say=lambda s: None)
    assert "  1. x - higher when drop is higher" in lines


def test_cancel():
    assert causes.run(_df(50), _inputs(["0"]), say=lambda s: None) is None


def test_menu_proxy_8_then_stop():
    seen, res = [], []
    ask = causes.menu_proxy(_inputs(["8", "0", "0"], seen), _df(50), res, say=lambda s: None)
    menu = "Analysis (1 = Comparison, 7 = Plausible ranges, Enter or 0 = stop): "
    assert ask(menu) == "0" and res == []
    assert ("8 = Possible causes" in seen[0]) == causes.SHOW_IN_MENU


def test_cli_wrapped():
    assert getattr(cli.analysis_menu, "_causes", False)
