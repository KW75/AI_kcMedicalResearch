"""
Pytest configuration and shared fixtures.
"""
import sys
from pathlib import Path

# Ensure SOURCE_CODE is importable
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "SOURCE_CODE"))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


# --- Session 53 B7: no test opens a real browser window ------------------------
import webbrowser as _s53_webbrowser

import pytest as _s53_pytest


@_s53_pytest.fixture(autouse=True)
def browser_opened(monkeypatch):
    """Every test: webbrowser.open records the address instead of opening a
    window (the data_analysis report opens report.html). Ask for this
    fixture by name to see what would have opened."""
    opened = []

    def _record(url, *args, **kwargs):
        opened.append(url)
        return True

    monkeypatch.setattr(_s53_webbrowser, "open", _record)
    return opened
