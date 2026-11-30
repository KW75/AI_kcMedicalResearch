"""Session 53 (cont. 26): prompt audit.

Writer, editor, QA and researcher prompt files were never sent to the AI
(menus 2 and 4 use prompts written in their pipeline code), so they are
deleted with their table entries. The RCT Search prompts that do run no
longer ask the user questions or check result counts; the Validator also
gets the PICO question; RCT filters only where validated, none on CENTRAL;
no language limit by default. The verdict wording read by
_validator_verdict stays.
"""
import importlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "SOURCE_CODE"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))
PROMPTS = SRC / "prompts"
RCT_DOCS = ROOT / "docs" / "rct_search"
RCT_PY = SRC / "pipelines" / "rct_search" / "rct_search.py"
UNUSED = ["writer-prompt.md", "editor-prompt.md", "qa-prompt.md",
          "researcher-prompt.md"]


def _read(p):
    return p.read_text(encoding="utf-8")


def test_unused_prompt_files_are_deleted():
    left = [n for n in UNUSED if (PROMPTS / n).exists()]
    assert not left, left


def test_role_tables_have_only_modes_that_read_prompt_files():
    main = importlib.import_module("main")
    assert not hasattr(main, "ROLE_FILES_WRITING")
    assert not hasattr(main, "ROLE_FILES_SEARCH")
    assert set(main.ALL_MODES) == {"coding", "rct_search"}
    for role in ("Writer", "Editor", "QA", "Researcher"):
        assert role not in main.DOC_FILES_BY_ROLE, role


def test_list_roles_says_when_a_mode_has_no_prompt_files(capsys):
    main = importlib.import_module("main")
    main.list_roles(mode="writing")
    out = capsys.readouterr().out
    assert "has no role prompt files" in out
    assert "writer-prompt.md" not in out


def test_validator_gets_the_pico_question():
    text = _read(RCT_PY)
    assert "## PICO Question (from the Formulator)" in text
    assert "pico_for_check = formulator_response or" in text


def test_report_points_to_input_appraisal_not_urls_or_src():
    text = _read(RCT_PY)
    assert "copy URLs" not in text
    assert "src/main.py" not in text
    assert "input/appraisal/" in text


def test_validator_prompt_keeps_verdict_wording_and_drops_result_counts():
    text = _read(PROMPTS / "validator-prompt.md")
    for phrase in ("Overall decision:", "APPROVED FOR DOWNLOAD",
                   "REQUIRES REFINEMENT"):
        assert phrase in text, phrase
    assert "zero results" not in text
    assert "Results volume" not in text
    assert "no result counts" in text


def test_validation_criteria_has_no_result_count_checks():
    text = _read(RCT_DOCS / "validation-criteria.md")
    assert "Results review" not in text
    assert "zero-result" not in text
    assert "No RCT filter on CENTRAL" in text
    assert "Web of Science" in text


def test_formulator_states_assumptions_instead_of_asking():
    text = _read(PROMPTS / "formulator-prompt.md")
    assert "ask a clarifying question" not in text
    assert "Ask the user" not in text
    assert "(assumed)" in text
    for label in ("P (Population)", "I (Intervention)", "C (Comparison)",
                  "O (Outcome)"):
        assert label in text, label


def test_rct_filter_and_language_rules():
    guide = _read(RCT_DOCS / "database-guide.md")
    searcher = _read(PROMPTS / "searcher-prompt.md")
    assert "Language: English" not in guide
    assert "Language: no restriction" in guide
    assert "CENTRAL: no filter" in guide
    assert "no validated filter" in guide
    assert "CENTRAL already holds trials" in searcher
    assert "No language restriction" in searcher


def test_coding_prompts_need_no_developer_only_files():
    for name in ("builder-prompt.md", "reviewer-prompt.md"):
        assert "docs/project/" not in _read(PROMPTS / name), name
    builder = _read(PROMPTS / "builder-prompt.md")
    assert "Ask for clarification" not in builder
    assert "`python # filename.py)" not in builder


def test_writing_report_prompt_says_each_rule_once():
    text = _read(PROMPTS / "writing-report-prompt.md")
    assert text.count("Do not pad") == 1
    assert text.count("Be direct, specific, and professional") == 1


def test_rewritten_files_are_plain_ascii():
    files = [PROMPTS / "formulator-prompt.md", PROMPTS / "searcher-prompt.md",
             PROMPTS / "validator-prompt.md",
             PROMPTS / "writing-report-prompt.md",
             RCT_DOCS / "database-guide.md",
             RCT_DOCS / "validation-criteria.md"]
    bad = [f.name for f in files if any(ord(c) > 127 for c in _read(f))]
    assert not bad, bad
