import sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "SOURCE_CODE"))
from pipelines.data_analysis import coding, scores  # noqa: E402

MX = [5, 4, 3, 3, 2, 3, 4, 3, 3]


def _cait(rows, wk="wk0"):
    return pd.DataFrame({f"{wk}_CAIT{i + 1}": [r[i] for r in rows] for i in range(9)})


def test_cait_total():
    df = _cait([MX, MX[:8] + [None], [9] + MX[1:]])
    out, notes = scores.add_scores(df)
    t = out["wk0_CAIT_total"]
    assert t[0] == 30 and pd.isna(t[1]) and pd.isna(t[2])
    assert any("out of range" in n for n in notes)


def test_faam_pct():
    d = {f"wk16_FAAM{i}": [4, 4] for i in range(1, 22)}
    d["wk16_FAAM21"] = [None, 4]
    for i in (18, 19, 20):
        d[f"wk16_FAAM{i}"] = [4, None]
    d.update({f"wk16_FAAM{i}": [2, 2] for i in range(22, 29)})
    out, _ = scores.add_scores(pd.DataFrame(d))
    assert out["wk16_FAAM_ADL_pct"][0] == 100 and pd.isna(out["wk16_FAAM_ADL_pct"][1])
    assert out["wk16_FAAM_Sport_pct"].tolist() == [50, 50]


def test_sebt_affected_side():
    d = {"wk0_CAIT0": [1, 0], "Right_Leg_Length_wk0": [100, 100], "Left_Leg_Length_wk0": [80, 80]}
    for dname in ("Anterior", "Posteromedial", "Posterolateral"):
        for t in (1, 2, 3):
            d[f"R{dname}{t}_wk0"] = [50, 50]
            d[f"L{dname}{t}_wk0"] = [80, 80]
    out, _ = scores.add_scores(pd.DataFrame(d))
    assert out["wk0_SEBT_Anterior_pctLL"].tolist() == [100, 50]
    assert out["wk0_SEBT_composite_pctLL"].tolist() == [100, 50]


def test_no_trial_columns_no_change():
    df = pd.DataFrame({"a": [1, 2]})
    out, notes = scores.add_scores(df)
    assert list(out.columns) == ["a"] and notes == []


def test_hook_adds_scores(tmp_path):
    said = []
    out = coding.apply_folder_codebooks(_cait([MX]), tmp_path, said.append)
    assert out["wk0_CAIT_total"][0] == 30
    assert any(s.startswith("[SCORE] added") for s in said)
