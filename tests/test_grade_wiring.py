"""Known Issue #70 / Next work item 23: run_appraisal writes the app's GRADE level.

A fake model returns the real run 062734 report (tests/fixtures). The .md and
.docx reports must carry the app's line (Very Low, mismatch flagged) under
'## 7. Overall Judgement', the console must print it, and the model's own
text stays. All output goes to tmp_path.
"""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "SOURCE_CODE") not in sys.path:
    sys.path.insert(0, str(ROOT / "SOURCE_CODE"))

from pipelines.appraisal import appraisal as ap  # noqa: E402

FIXTURE = ROOT / "tests" / "fixtures" / "appraisal_ang_20261201_062734.md"
APP_LINE = "GRADE level calculated by the app: Very Low"
FLAG = "Model wrote Moderate; the steps give Very Low"


@pytest.fixture
def run(tmp_path, monkeypatch, capsys):
    answer = FIXTURE.read_text(encoding="utf-8")
    real_paths = ap._paths

    def fake_paths(root):
        p = dict(real_paths(root))
        for key in ("input", "output", "reports"):
            p[key] = tmp_path / key
        return p

    monkeypatch.setattr(ap, "_paths", fake_paths)
    monkeypatch.setattr(ap, "_load_input_files", lambda d: [("ang_062734", "article text", ".txt")])
    monkeypatch.setattr(ap, "_load_guidelines", lambda d: "")
    ap.run_appraisal([], lambda *a, **k: answer, verbose=False, local=False)
    return tmp_path, capsys.readouterr().out


def _one(folder, pattern):
    hits = list(folder.glob(pattern))
    assert len(hits) == 1, hits
    return hits[0]


def test_md_report_has_app_level_under_overall_judgement(run):
    tmp, _ = run
    lines = _one(tmp / "output", "APPRAISAL_*.md").read_text(encoding="utf-8").splitlines()
    i = next(n for n, ln in enumerate(lines) if ln.startswith("## 7. Overall Judgement"))
    assert lines[i + 1].startswith(APP_LINE)
    assert FLAG in lines[i + 1]


def test_docx_report_has_app_level(run):
    import docx
    tmp, _ = run
    d = docx.Document(str(_one(tmp / "output", "APPRAISAL_*.docx")))
    text = "\n".join(p.text for p in d.paragraphs)
    assert APP_LINE in text and FLAG in text


def test_console_prints_grade_line(run):
    _, out = run
    assert f"[GRADE] {APP_LINE}" in out


def test_model_text_is_kept(run):
    tmp, _ = run
    md = _one(tmp / "output", "APPRAISAL_*.md").read_text(encoding="utf-8")
    assert "* **Quality of evidence:** Moderate." in md
