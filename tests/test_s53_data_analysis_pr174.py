"""Tests for PR #174 (Session 53): codebook note, capping, small clusters, one-line ranges."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "SOURCE_CODE"))
from pipelines.data_analysis import coding_quiet as cq  # noqa: E402
from pipelines.data_analysis import menu_extra as mx  # noqa: E402

QUIET = lambda *a, **k: None  # noqa: E731


class Fake:
    def __init__(self, answers):
        self.answers = list(answers)

    def __call__(self, prompt=""):
        return self.answers.pop(0) if self.answers else ""


def test_codebook_no_match_one_line():
    lines = ["[CODING] Data_coding.docx: 16 coded variable(s)", "[CODING] codebook covers 0 of 40 column(s)", "[RANGE] x"]
    assert cq.filter_lines(lines) == ["[CODING] Data_coding.docx: matches no column of this table - not used", "[RANGE] x"]
    keep = ["[CODING] a.docx: 16 coded variable(s)", "[CODING] codebook covers 54 of 527 column(s)"]
    assert cq.filter_lines(keep) == keep


def test_quiet_wrapper(monkeypatch, capsys):
    monkeypatch.setattr(cq, "FORCE", True)

    def f(df, folder, source=None):
        print("[CODING] c.docx: 3 coded variable(s)")
        print("[CODING] codebook covers 0 of 5 column(s)")
        return df

    w = cq.quiet(f)
    assert w(1, 2) == 1
    assert capsys.readouterr().out.strip() == "[CODING] c.docx: matches no column of this table - not used"
    assert cq.quiet(w) is w


def test_cli_hooked_174():
    from pipelines.data_analysis import cli, coding  # noqa: F401
    assert getattr(coding.apply_folder_codebooks, "_pr174", False)


def test_cap_limits_rare_column():
    s = pd.Series([0.0] * 995 + [1.0, 1.0, 2.0, 3.0, 50.0])
    X, n, cols = mx._cap(pd.DataFrame({"w": s}))
    assert X["w"].max() == 3 and X["w"].nunique() == 4 and n == 1 and cols == 1


def test_tiny_cluster_warned_left_out_and_capping_helps():
    rng = np.random.default_rng(1)
    df = pd.DataFrame(rng.normal(0, 1, size=(200, 2)), columns=["x", "y"])
    df.loc[0, ["x", "y"]] = [500.0, 500.0]
    blocks = []
    mx.run_clustering(df, Fake(["1-2", "n", "2", ""]), blocks, echo=QUIET)
    assert any(ln.startswith("Warning: ") for ln in blocks[0][1])
    assert any("left out of cluster_k2" in ln for ln in blocks[0][1])
    assert df["cluster_k2"].isna().sum() == 1
    df2, blocks = df[["x", "y"]].copy(), []
    mx.run_clustering(df2, Fake(["1-2", "", "2", ""]), blocks, echo=QUIET)
    assert not any(ln.startswith("Warning: ") for ln in blocks[0][1])
    assert any(ln.startswith("Extreme values capped") for ln in blocks[0][1])


def test_range_one_line(monkeypatch):
    monkeypatch.setitem(mx.STATE, "source", None)
    df = pd.DataFrame({"age": [8.0, 15.0, 16.0, 17.0, 50.0]})
    mx.run_ranges(df, Fake(["age, 13, 20", "", ""]), [], echo=QUIET)
    assert df["age"].isna().sum() == 2
    msgs = []
    mx.run_ranges(df, Fake(["age, 13.20", ""]), [], echo=msgs.append)
    assert any("two commas" in m for m in msgs)
