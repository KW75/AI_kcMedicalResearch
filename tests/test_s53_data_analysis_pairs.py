"""Tests for data file + description file pairs (Session 53, PR #169)."""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "SOURCE_CODE"))
from pipelines.data_analysis import pairs  # noqa: E402

NAMES = """6. Number of attributes: 32 (ID, diagnosis, 30 real-valued input features)

7. Attribute information

1) ID number
2) Diagnosis (M = malignant, B = benign)
3-32)

Ten real-valued features are computed for each cell nucleus:

    a) radius (mean of distances from center to points on the perimeter)
    b) texture (standard deviation of gray-scale values)
    c) perimeter
    d) area
    e) smoothness (local variation in radius lengths)
    f) compactness (perimeter^2 / area - 1.0)
    g) concavity (severity of concave portions of the contour)
    h) concave points (number of concave portions of the contour)
    i) symmetry
    j) fractal dimension ("coastline approximation" - 1)

The mean, standard error, and "worst" or largest (mean of the three
largest values) of these features were computed for each image,
resulting in 30 features.

8. Missing attribute values: none
"""

QUIET = lambda m: None  # noqa: E731


def _row(i, dx):
    return ",".join([str(840000 + i), dx] + [f"{(i + 1) * 0.1 + j:.4f}" for j in range(30)])


def _toy(folder):
    (folder / "toy.data").write_text("\n".join(_row(i, "MB"[i % 2]) for i in range(4)) + "\n", encoding="utf-8")
    (folder / "toy.names").write_text(NAMES, encoding="utf-8")


def test_parse_wdbc_names():
    cols, codes, found = pairs.parse_names(NAMES, 32)
    assert found == 32
    assert cols[:3] == ["id_number", "diagnosis", "radius_mean"]
    assert cols[9] == "concave_points_mean" and cols[12] == "radius_se"
    assert cols[22] == "radius_worst" and cols[31] == "fractal_dimension_worst"
    assert codes["diagnosis"] == {"M": "Malignant", "B": "Benign"}


def test_prepare_folder_writes_csv_and_keeps_originals(tmp_path):
    _toy(tmp_path)
    before = (tmp_path / "toy.data").read_bytes()
    msgs = pairs.prepare_folder(tmp_path, echo=QUIET)
    out = tmp_path / "toy_with_names.csv"
    assert out.exists() and (tmp_path / "toy.data").read_bytes() == before
    df = pd.read_csv(out, encoding="utf-8-sig")
    assert list(df.columns[:2]) == ["diagnosis", "radius_mean"] and df.shape == (4, 31)
    assert sorted(df["diagnosis"].unique()) == ["Benign", "Malignant"]
    assert any("left out id_number" in m for m in msgs)
    assert any("up to date" in m for m in pairs.prepare_folder(tmp_path, echo=QUIET))


def test_txt_endings_whitespace_and_question_mark(tmp_path):
    (tmp_path / "t.data.txt").write_text("1 2.5 ?\n2 3.5 4\n", encoding="utf-8")
    (tmp_path / "t.names.txt").write_text(
        "7. Attribute information\n   1) Width\n   2) Height (cm)\n   3) Score\n8. Missing attribute values: ?\n",
        encoding="utf-8")
    pairs.prepare_folder(tmp_path, echo=QUIET)
    df = pd.read_csv(tmp_path / "t_with_names.csv", encoding="utf-8-sig")
    assert list(df.columns) == ["width", "height", "score"]
    assert df["score"].isna().sum() == 1


def test_data_without_names_is_left_alone(tmp_path):
    (tmp_path / "x.data").write_text("1,2\n", encoding="utf-8")
    assert pairs.prepare_folder(tmp_path, echo=QUIET) == []
    assert not list(tmp_path.glob("*.csv"))


def test_names_without_list_gives_col_names(tmp_path):
    (tmp_path / "y.data").write_text("1,2\n3,4\n", encoding="utf-8")
    (tmp_path / "y.names").write_text("Just a description.\n", encoding="utf-8")
    msgs = pairs.prepare_folder(tmp_path, echo=QUIET)
    df = pd.read_csv(tmp_path / "y_with_names.csv", encoding="utf-8-sig")
    assert list(df.columns) == ["col1", "col2"]
    assert any("no column list" in m for m in msgs)


def test_missing_folder_is_quiet(tmp_path):
    assert pairs.prepare_folder(tmp_path / "missing", echo=QUIET) == []


def test_file_list_hook_converts_pair(tmp_path, monkeypatch):
    """PR #169 hook in cli.list_inputs: the pair is converted before the file list is made."""
    from pipelines.data_analysis import cli as _m
    _toy(tmp_path)
    monkeypatch.setattr("builtins.input", lambda *a, **k: "0")
    pass
    try:
        _m.list_inputs(**{"folder": tmp_path})
    except (Exception, SystemExit):
        pass
    assert (tmp_path / "toy_with_names.csv").exists()
