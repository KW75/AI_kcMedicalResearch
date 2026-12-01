"""Tests for clustering and plausible ranges (Session 53, PR #173)."""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "SOURCE_CODE"))
from pipelines.data_analysis import menu_extra as mx  # noqa: E402

MENU = "Analysis (1 = Comparison, 2 = Effect size, 3 = Correlation, 4 = Random forest, 5 = Trial tables, Enter or 0 = stop): "
QUIET = lambda *a, **k: None  # noqa: E731


class Fake:
    def __init__(self, answers):
        self.answers, self.prompts = list(answers), []

    def __call__(self, prompt=""):
        self.prompts.append(prompt)
        return self.answers.pop(0) if self.answers else ""


def _blobs():
    rng = np.random.default_rng(0)
    a = rng.normal(0, 0.3, size=(30, 3))
    b = rng.normal(5, 0.3, size=(30, 3))
    df = pd.DataFrame(np.vstack([a, b]), columns=["x", "y", "z"])
    df["grp"] = ["A"] * 30 + ["B"] * 30
    return df


def test_ranges_apply_and_text():
    df = pd.DataFrame({"age": [8.4, 15.0, 18.0, 106.7, None], "g": list("abcde")})
    lines = mx.apply_ranges(df, {"age": {"min": 13, "max": 20}})
    assert df["age"].isna().sum() == 3
    assert "2 value(s) outside 13 to 20" in lines[0]
    assert mx.range_text({"min": None, "max": 20}) == "at most 20"


def test_read_write_ranges(tmp_path):
    p = tmp_path / "d.ranges.json"
    assert mx.read_ranges(p) == ({}, None)
    p.write_text("{bad", encoding="utf-8")
    r, problem = mx.read_ranges(p)
    assert r is None and "could not be read" in problem
    mx.write_ranges(p, {"age": {"min": 13.0, "max": None}})
    data = json.loads(p.read_text(encoding="utf-8"))
    assert data["age"] == {"min": 13, "max": None} and "_note" in data
    assert mx.read_ranges(p) == ({"age": {"min": 13.0, "max": None}}, None)


def test_extend_load_applies_saved_ranges(tmp_path):
    src = tmp_path / "d.csv"
    mx.write_ranges(tmp_path / "d.ranges.json", {"age": {"min": 13, "max": 20}})

    def load(df, folder, source=None):
        return df

    wrapped = mx.extend_load(load)
    df = pd.DataFrame({"age": [10.0, 15.0, 30.0]})
    wrapped(df, tmp_path, source=src)
    assert df["age"].isna().sum() == 2
    assert mx.STATE["source"] == src
    assert mx.extend_load(wrapped) is wrapped


def test_pick_many():
    cols = ["a", "b", "c", "d", "e"]
    assert mx._pick_many("2-4, e", cols) == ([1, 2, 3, 4], [])
    assert mx._pick_many("9, zz", cols)[1] == ["9", "zz"]


def test_clustering_fixed_k():
    df, blocks = _blobs(), []
    mx.run_clustering(df, Fake(["1-3", "n", "2", "grp", ""]), blocks, echo=QUIET)
    name, lines = blocks[0]
    assert name == "Clustering"
    assert any("Cluster sizes: C1 30 (50.0%), C2 30 (50.0%)" in ln for ln in lines)
    assert sorted(df["cluster_k2"].unique()) == ["C1", "C2"]
    assert any(ln.startswith("grp by cluster") for ln in lines)


def test_clustering_scan_and_suggestion():
    df, blocks = _blobs(), []
    mx.run_clustering(df, Fake(["", "", "", ""]), blocks, echo=QUIET)
    assert any("Suggested k = 2" in ln for ln in blocks[0][1])
    assert "cluster_k2" in df.columns


def test_too_few_columns():
    with pytest.raises(ValueError):
        mx.run_clustering(_blobs(), Fake(["x"]), [], echo=QUIET)


def test_menu_options(monkeypatch):
    monkeypatch.setattr(mx, "FORCE", True)
    monkeypatch.setitem(mx.STATE, "source", None)

    def menu(df, input_fn=input):
        while True:
            if input_fn(MENU).strip() in ("", "0"):
                return []

    df = pd.DataFrame({"age": [8.0, 15.0, 16.0, 17.0, 50.0]})
    fake = Fake(["7", "age", "13", "20", "", "", "0"])
    res = mx.extend_menu(menu)(df, input_fn=fake)
    assert "6 = Clustering, 7 = Plausible ranges, Enter or 0 = stop" in fake.prompts[0]
    assert res and res[0][0] == "Plausible ranges"
    assert df["age"].isna().sum() == 2


def test_inactive_without_force(monkeypatch):
    monkeypatch.setattr(mx, "FORCE", False)

    def menu(df, input_fn=input):
        return [input_fn(MENU)]

    fake = Fake(["0"])
    assert mx.extend_menu(menu)(pd.DataFrame({"a": [1]}), input_fn=fake) == ["0"]
    assert fake.prompts == [MENU]


def test_cli_hooked():
    from pipelines.data_analysis import cli, coding
    assert getattr(cli.analysis_menu, "_pr173", False)
    assert getattr(coding.apply_folder_codebooks, "_pr173", False)


def test_folder_notes_ranges(tmp_path):
    from pipelines.data_analysis import folder_notes
    used, other = folder_notes.describe(tmp_path, ["a.csv"], ["a.ranges.json"])
    assert any("plausible ranges for a.csv" in u for u in used) and other == []
