"""Session 53 (cont. 27): appraisal local article limit from the guidelines.

The guidelines sent with every article grew to ~12,000 characters, but the
local limit was a fixed 80,000 for the article alone; Ollama drops the
start of a prompt that is too long, i.e. the guidelines. The limit is now
min(80,000, 90,000 - system prompt with guidelines - task text). Also: the
guide's sign rule and five GRADE domains; the user readme and the
architecture notes describe the change.
"""
import sys
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "SOURCE_CODE"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import pipelines.appraisal.appraisal as ap  # noqa: E402

GUIDE = ROOT / "docs" / "appraisal" / "appraisal-guide.md"
README = ROOT / "Readme" / "readme_appraisal_pipeline.txt"
ARCH = ROOT / "docs" / "project" / "architecture.md"
ANG_CHARS = 32_555


def _norm(p):
    return " ".join(p.read_text(encoding="utf-8").split())


def _run(tmp_path, docs, files, **kw):
    dirs = {k: tmp_path / k for k in ("docs", "input", "output", "reports")}
    for d in dirs.values():
        d.mkdir(parents=True)
    for name, text in docs.items():
        (dirs["docs"] / name).write_text(text, encoding="utf-8")
    for name, text in files.items():
        (dirs["input"] / name).write_text(text, encoding="utf-8")
    prompts = []

    def fake_llm(system_prompt, user_prompt):
        prompts.append(user_prompt)
        return "Mock appraisal"

    with patch("pipelines.appraisal.appraisal._paths") as mp:
        mp.return_value = {"doc_root": dirs["docs"], "input": dirs["input"],
                           "output": dirs["output"], "reports": dirs["reports"]}
        ap.run_appraisal(direct_instructions=[], call_llm_fn=fake_llm,
                         verbose=False, **kw)
    return prompts


def test_limit_is_the_cap_with_no_guidelines():
    assert ap.local_article_limit("") == ap.APPRAISAL_LOCAL_MAX_CHARS == 80_000


def test_each_guideline_character_lowers_the_limit():
    g = "x" * 20_000
    a = ap.local_article_limit(g)
    b = ap.local_article_limit(g + "y" * 5_000)
    assert a < 80_000
    assert b == a - 5_000


def test_shipped_guidelines_leave_room_for_the_ang_paper():
    g = ap._load_guidelines(ROOT / "docs" / "appraisal")
    limit = ap.local_article_limit(g)
    assert ANG_CHARS < 70_000 < limit < 80_000


def test_prompt_at_the_limit_fits_the_budget():
    g = ap._load_guidelines(ROOT / "docs" / "appraisal")
    lim = ap.local_article_limit(g, [], "stem")
    total = (len(ap._system_prompt(g))
             + len(ap._appraiser_user_prompt([], "A" * lim, "stem")))
    assert total <= ap.LOCAL_PROMPT_BUDGET


def test_local_run_skips_by_guideline_limit_cloud_does_not(tmp_path):
    docs = {"custom.md": "C" * 20_000}
    article = {"a.txt": "A" * 75_000}
    assert _run(tmp_path / "local", docs, article, local=True) == []
    assert len(_run(tmp_path / "cloud", docs, article, local=False)) == 1


def test_skip_message_names_the_guidelines(tmp_path, capsys):
    _run(tmp_path, {}, {"long.txt": "L" * 80_001}, local=True)
    out = capsys.readouterr().out
    assert "too large for local AI" in out
    assert "with the current guidelines in docs/appraisal/" in out


def test_guide_has_the_sign_rule():
    text = _norm(GUIDE)
    assert "never a hyphen between a mean and an SD" in text
    assert "(sign to check in the PDF)" in text


def test_guide_asks_for_all_five_grade_domains():
    text = _norm(GUIDE)
    assert "Check all five GRADE domains" in text
    assert "a surrogate outcome counts" in text


def test_user_readme_describes_the_limit():
    text = _norm(README)
    assert "room left after the guidelines" in text
    assert "never more than 80,000" in text


def test_architecture_is_current():
    text = _norm(ARCH)
    assert "menus 1-5 read them" not in text
    assert "It still creates an empty tests/ folder" not in text
    assert "local_article_limit()" in text
