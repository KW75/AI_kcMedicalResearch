"""Session 54: Qwen (Alibaba Cloud Model Studio) links.
The old portal https://dashscope.aliyuncs.com is obsolete; keys come from the
Model Studio console. Every hard-coded default base URL must be the same."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT = "https://dashscope-intl.aliyuncs.com/compatible-mode/v1"


def _read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def test_env_example_has_no_obsolete_portal_link():
    text = _read(".env.example")
    assert "# https://dashscope.aliyuncs.com" not in text
    assert "modelstudio.console.alibabacloud.com" in text


def test_setup_guide_explains_model_studio_key():
    text = _read("Readme/Setup_Instructions_for_Users.txt")
    assert "modelstudio.console.alibabacloud.com" in text
    assert "DASHSCOPE_BASE_URL" in text


def test_code_defaults_agree():
    for rel in ("SOURCE_CODE/providers.py", "SOURCE_CODE/cloud_models.py",
                "SOURCE_CODE/pipelines/sr/src/screening/relevance_screener.py",
                "SOURCE_CODE/pipelines/sr/src/screening/rob2_tool.py"):
        assert DEFAULT in _read(rel), rel
