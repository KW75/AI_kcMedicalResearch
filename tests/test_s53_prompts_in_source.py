"""Session 53: the role prompts live in SOURCE_CODE/prompts/.

They were in a top-level prompts/ folder, which looked like user settings.
Menus 1-5 read them (look 22), so they are part of the app and sit with the
code. PathManager must not create an empty prompts folder at start.
"""
import importlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "SOURCE_CODE"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))
PROMPTS = SRC / "prompts"
FILES = [
    "appraisal-prompt.md", "builder-prompt.md", "editor-prompt.md",
    "formulator-prompt.md", "methodologist-prompt.md", "qa-prompt.md",
    "researcher-prompt.md", "reviewer-prompt.md", "searcher-prompt.md",
    "summariser-prompt.md", "tester-prompt.md", "validator-prompt.md",
    "writer-prompt.md", "writing-report-prompt.md",
]


def test_all_prompt_files_are_in_source_code():
    missing = [n for n in FILES if not (PROMPTS / n).is_file()]
    assert not missing, missing


def test_no_top_level_prompts_folder():
    assert not (ROOT / "prompts").exists()


def test_main_reads_prompts_from_source_code():
    main = importlib.import_module("main")
    assert Path(main.AI_DIR).resolve() == PROMPTS.resolve()


def test_every_role_prompt_is_in_source_code():
    main = importlib.import_module("main")
    tables = [main.ROLE_FILES_CODING, main.ROLE_FILES_WRITING,
              main.ROLE_FILES_RCT_SEARCH, main.ROLE_FILES_APPRAISAL,
              main.ROLE_FILES_SEARCH]
    paths = [Path(cfg["prompt"]) for t in tables for cfg in t.values()]
    paths.append(Path(main.AI_DIR) / "writing-report-prompt.md")
    assert sorted(p.name for p in paths) == sorted(FILES)
    for p in paths:
        assert p.resolve().parent == PROMPTS.resolve(), p
        assert p.is_file(), p


def test_rct_search_reads_prompts_from_source_code():
    m = importlib.import_module("pipelines.rct_search.rct_search")
    assert Path(m.AI_DIR).resolve() == PROMPTS.resolve()


def test_path_manager_points_to_source_code_and_makes_no_prompts_folder(
        tmp_path):
    from utils.path_utils import PathManager
    pm = PathManager(project_root=tmp_path)
    assert pm.prompts_dir == tmp_path / "SOURCE_CODE" / "prompts"
    assert not (tmp_path / "prompts").exists()
    assert not (tmp_path / "SOURCE_CODE" / "prompts").exists()


def test_architecture_tree_shows_prompts_inside_source_code():
    text = (ROOT / "docs" / "project" / "architecture.md").read_text(
        encoding="utf-8")
    lines = text.splitlines()
    assert "prompts/samd/ planned" not in text
    src = [i for i, l in enumerate(lines) if "+-- SOURCE_CODE/" in l]
    new = [i for i, l in enumerate(lines) if "+-- prompts/" in l]
    assert len(src) == 1 and len(new) == 1
    assert new[0] > src[0]
    assert lines[new[0]].index("+--") > lines[src[0]].index("+--")
    assert "role prompts read by menus 1-5" in lines[new[0]]
