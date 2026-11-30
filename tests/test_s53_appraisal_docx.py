"""Session 53 (cont. 24): the Appraisal .docx turns **bold** and *italic*
inside bullet and numbered lines into real bold/italic runs, drops the
extra spaces of '*   ' bullets, and treats ***, * * *, ___ like --- as a
separator (no stray marks). Lines from the real after run 20261130_223307
(Ollama gemma4:e4b, Ang 2010).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "SOURCE_CODE"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))


def _paras(tmp_path, lines):
    from pipelines.appraisal import appraisal
    from docx import Document
    out = tmp_path / "report.docx"
    appraisal._write_docx(out, "\n".join(lines), title="")
    paras = Document(str(out)).paragraphs
    assert paras[-1].text == appraisal.DISCLOSURE
    return paras[:-1]


def _bold(paras):
    return [r.text for p in paras for r in p.runs if r.bold]


def test_bullet_bold_becomes_a_bold_run(tmp_path):
    paras = _paras(tmp_path, [
        "*   **Full citation**: Ang DC et al. 2010",
        "- **Study design**: Randomized Controlled Trial (RCT)",
    ])
    bullets = [p for p in paras if p.style.name == "List Bullet"]
    assert len(bullets) == 2
    assert all("**" not in p.text for p in paras)
    assert _bold(paras) == ["Full citation", "Study design"]


def test_numbered_line_bold_becomes_a_bold_run(tmp_path):
    paras = _paras(tmp_path, ["1. **Identify** the study design."])
    numbered = [p for p in paras if p.style.name == "List Number"]
    assert len(numbered) == 1
    assert numbered[0].text == "Identify the study design."
    assert _bold(paras) == ["Identify"]


def test_star_bullet_has_no_leading_spaces(tmp_path):
    paras = _paras(tmp_path, ["*   Plain bullet text"])
    bullets = [p for p in paras if p.style.name == "List Bullet"]
    assert [p.text for p in bullets] == ["Plain bullet text"]


def test_separator_lines_leave_no_stray_marks(tmp_path):
    paras = _paras(tmp_path, ["Before", "***", "* * *", "___", "---", "After"])
    texts = [p.text for p in paras]
    assert "Before" in texts and "After" in texts
    for t in texts:
        assert "*" not in t and "_" not in t and "-" not in t, repr(t)


def test_real_after_run_lines_have_no_markdown_left(tmp_path):
    paras = _paras(tmp_path, [
        "## 5. Risk of Bias",
        "*   **Randomisation process**: Low risk (Implied by RCT design, "
        "though concealment method is not specified).",
        "*   **Missing outcome data**: Some concerns (4 participants, 12.5%, "
        "did not complete all assessments).",
        "",
        "**Overall RoB 2 rating**: Some concerns",
        "",
        "***",
        "",
        "### Evidence Quality Statement",
    ])
    assert all("*" not in p.text for p in paras)
    assert _bold(paras) == ["Randomisation process", "Missing outcome data",
                            "Overall RoB 2 rating"]
