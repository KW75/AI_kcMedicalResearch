"""Session 53 (cont. 22): tidy paths before the colleague zip.

PathManager made an empty tests/ folder in every user's copy at first start
(only a git clone has tests/). DOC_FILES_BY_ROLE listed three docs/coding/
files that moved to docs/project/ (developer-only).
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_pathmanager_does_not_create_tests_folder(tmp_path):
    from utils.path_utils import PathManager
    pm = PathManager(tmp_path)
    assert not (tmp_path / "tests").exists()
    assert not hasattr(pm, "tests_dir")
    for name in ("input", "output", "reports"):
        assert (tmp_path / name).is_dir(), name


def test_doc_files_by_role_lists_only_existing_files():
    import main
    missing = [f"{role}: {p}" for role, files in main.DOC_FILES_BY_ROLE.items()
               for p in files if not Path(p).is_file()]
    assert not missing, missing


def test_architecture_no_longer_reports_the_gap():
    text = " ".join((ROOT / "docs" / "project" / "architecture.md")
                    .read_text(encoding="utf-8").split())
    assert "Known gap: DOC_FILES_BY_ROLE" not in text
    assert "read only by list_roles" in text
