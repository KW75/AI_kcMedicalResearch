"""Session 53 (cont. 23): Appraisal (menu 3) - the app writes the
disclosure, the guide uses each tool's own bias scale, plain-text output,
Evidence Quality Statement, and the unused appraisal role prompts are gone.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "SOURCE_CODE"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

GUIDE = ROOT / "docs" / "appraisal" / "appraisal-guide.md"
REMOVED = ("appraisal-prompt.md", "methodologist-prompt.md",
           "summariser-prompt.md")


def _ap():
    from pipelines.appraisal import appraisal
    return appraisal


def _text(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def test_md_report_ends_with_the_apps_disclosure(tmp_path, monkeypatch):
    ap = _ap()
    paths = {"doc_root": ROOT / "docs" / "appraisal",
             "input": tmp_path / "in", "output": tmp_path / "out",
             "reports": tmp_path / "rep"}
    paths["input"].mkdir()
    (paths["input"] / "paper.txt").write_text("An article.", encoding="utf-8")
    monkeypatch.setattr(ap, "_paths", lambda root: paths)
    ap.run_appraisal([], lambda s, u: "# Critical Appraisal Report\n\nBody.",
                     verbose=False)
    text = _text(next(paths["output"].glob("*.md")))
    assert text.startswith("# Critical Appraisal Report")
    assert text.rstrip().endswith("*" + ap.DISCLOSURE + "*")
    assert text.count(ap.DISCLOSURE) == 1
    from docx import Document
    doc = Document(str(next(paths["output"].glob("*.docx"))))
    body = "\n".join(p.text for p in doc.paragraphs)
    assert body.count(ap.DISCLOSURE) == 1


def test_ai_is_told_not_to_write_a_disclosure():
    p = _ap()._appraiser_user_prompt([], "An article.", "paper").lower()
    assert "append the disclosure" not in p
    assert "do not add a disclosure" in p


def test_system_prompt_asks_for_plain_text():
    s = _ap()._system_prompt("GUIDE").lower()
    assert "no tables" in s
    assert "no latex" in s
    assert "an medical" not in s


def test_both_prompts_ask_for_the_evidence_quality_statement():
    ap = _ap()
    assert "evidence quality statement" in ap._system_prompt("G").lower()
    user = ap._appraiser_user_prompt([], "A", "p").lower()
    assert "evidence quality statement" in user


def test_guide_uses_each_tools_own_bias_scale():
    g = _text(GUIDE)
    assert "Low / Moderate / High / Critical" not in g
    assert "Low / Some concerns / High" in g
    assert "High / Moderate / Low / Critically Low" in g


def test_guide_rates_unreported_rob2_methods_some_concerns():
    assert "Some concerns, not Low" in _text(GUIDE)


def test_guide_names_no_roles_that_never_run():
    g = _text(GUIDE)
    for role in ("Appraiser", "Methodologist", "Summariser"):
        assert role not in g, role


def test_guide_has_the_evidence_quality_statement():
    assert "### Evidence Quality Statement" in _text(GUIDE)


def test_unused_appraisal_prompts_are_removed():
    for name in REMOVED:
        assert not (SRC / "prompts" / name).exists(), name


def test_nothing_points_at_the_removed_prompts():
    main_text = _text(SRC / "main.py")
    for name in REMOVED:
        assert name not in main_text, name
    assert "ROLE_FILES_APPRAISAL" not in main_text
    app_text = _text(SRC / "pipelines" / "appraisal" / "appraisal.py")
    assert "-prompt.md" not in app_text
