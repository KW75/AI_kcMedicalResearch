"""Session 53 (cont. 18): launcher 10 Setup -> 6 Create desktop shortcuts.

SOURCE_CODE/desktop_shortcuts.py makes five shortcuts (app, Help page, input,
reports, output) with icons from assets/. The tests use a temporary app
folder and a temporary Desktop; they never touch the real Desktop and never
run PowerShell or osascript (run and link are fakes).
"""
import ast
import importlib
import importlib.util
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "SOURCE_CODE"))

NAMES = ["AI_kcMedicalResearch", "AI_kcMedicalResearch Help", "AI_kcMedicalResearch input",
         "AI_kcMedicalResearch reports", "AI_kcMedicalResearch output"]
ICONS = ["icon_AI_kcMedicalResearch", "icon_readme", "icon_input", "icon_reports", "icon_output"]


def _ds():
    return importlib.import_module("desktop_shortcuts")


def _launcher():
    spec = importlib.util.spec_from_file_location(
        "launcher_s53_shortcuts_under_test", ROOT / "scripts" / "launcher.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def _fake_app(tmp_path):
    base = tmp_path / "app folder"
    for rel in ("scripts/windows/AI_kcMedicalResearch_CLI.bat",
                "scripts/macos/Mac_kcMedicalResearch_CLI.sh",
                "Readme/flashcard-help.html"):
        (base / rel).parent.mkdir(parents=True, exist_ok=True)
        (base / rel).write_text("x", encoding="utf-8")
    (base / "assets").mkdir()
    for name in ICONS:
        for ext in (".ico", ".png"):
            (base / "assets" / f"{name}{ext}").write_bytes(b"icon")
    desk = tmp_path / "Desktop"
    desk.mkdir()
    return base, desk


def _win_run(calls, rc=0):
    def run(cmd, **kw):
        env = kw.get("env") or {}
        calls.append((cmd, env))
        if rc == 0 and env.get("KC_LNK"):
            Path(env["KC_LNK"]).write_text("new", encoding="utf-8")
        return subprocess.CompletedProcess(cmd, rc, "", "" if rc == 0 else "Access is denied.")
    return run


def test_setup_lists_item_6():
    la = _launcher()
    assert ("6", "Create desktop shortcuts") in [i[:2] for i in la.SETUP_ITEMS]


def test_setup_item_6_opens_the_shortcuts_screen(monkeypatch):
    la = _launcher()
    monkeypatch.setattr(la, "clear", lambda *a, **k: None)
    monkeypatch.setattr(la, "banner", lambda *a, **k: None)
    answers = iter(["6", "0"])
    prompts = []

    def fake_input(prompt, *a, **k):
        prompts.append(str(prompt))
        return next(answers)

    monkeypatch.setattr(la, "safe_input", fake_input)
    opened = []
    monkeypatch.setattr(la, "shortcuts_menu", lambda: opened.append(True), raising=False)
    la.setup_menu()
    assert opened == [True]
    assert any("[0-6]" in p for p in prompts)


def test_five_shortcuts_point_into_this_app_folder():
    ds = _ds()
    win = ds.items(ROOT, platform="win32")
    assert [s.name for s in win] == NAMES
    assert win[0].target == ROOT / "scripts" / "windows" / "AI_kcMedicalResearch_CLI.bat"
    assert win[1].target == ROOT / "Readme" / "flashcard-help.html"
    assert [s.target for s in win[2:]] == [ROOT / "input", ROOT / "reports", ROOT / "output"]
    for s, icon in zip(win, ICONS):
        assert s.icon == ROOT / "assets" / f"{icon}.ico"
        assert s.icon.is_file(), s.icon
        assert s.target.exists() or s.key in ("input", "reports", "output")
    mac = ds.items(ROOT, platform="darwin")
    assert mac[0].target == ROOT / "scripts" / "macos" / "Mac_kcMedicalResearch_CLI.sh"
    for s, icon in zip(mac, ICONS):
        assert s.icon == ROOT / "assets" / f"{icon}.png"
        assert s.icon.is_file(), s.icon


def test_icon_readme_is_small_with_the_same_sizes_as_the_others():
    for name in ("icon_readme.ico", "icon_input.ico"):
        data = (ROOT / "assets" / name).read_bytes()
        assert len(data) < 200_000, name
        _r, _kind, count = struct.unpack_from("<HHH", data, 0)
        sizes = []
        for k in range(count):
            w, h, _c, _x, _p, _bpp, _size, off = struct.unpack_from("<BBBBHHII", data, 6 + 16 * k)
            assert data[off:off + 8] == b"\x89PNG\r\n\x1a\n", name
            sizes.append((w or 256, h or 256))
        assert sizes == [(s, s) for s in (16, 24, 32, 48, 64, 128, 256)], name


def test_windows_makes_five_lnk_files_with_icons(tmp_path):
    ds = _ds()
    base, desk = _fake_app(tmp_path)
    calls = []
    results = ds.create_all(base, desk, platform="win32", run=_win_run(calls))
    assert [r[0] for r in results] == NAMES
    assert all(ok for _n, ok, _note in results), results
    assert sorted(p.name for p in desk.iterdir()) == sorted(f"{n}.lnk" for n in NAMES)
    assert len(calls) == 5
    for (cmd, env), icon in zip(calls, ICONS):
        assert cmd[0].lower() == "powershell"
        assert env["KC_ICON"] == str(base / "assets" / f"{icon}.ico")
    assert calls[0][1]["KC_TARGET"].endswith("AI_kcMedicalResearch_CLI.bat")
    assert calls[0][1]["KC_WORKDIR"] == str(base / "scripts" / "windows")
    assert calls[1][1]["KC_TARGET"] == str(base / "Readme" / "flashcard-help.html")
    for folder in ("input", "reports", "output"):
        assert (base / folder).is_dir(), folder


def test_windows_failure_is_reported_not_hidden(tmp_path):
    ds = _ds()
    base, desk = _fake_app(tmp_path)
    results = ds.create_all(base, desk, platform="win32", run=_win_run([], rc=1))
    assert not any(ok for _n, ok, _note in results)
    assert all("Access is denied." in note for _n, _ok, note in results)


def test_running_again_replaces_only_its_own_shortcuts(tmp_path):
    ds = _ds()
    base, desk = _fake_app(tmp_path)
    (desk / "other.lnk").write_text("keep", encoding="utf-8")
    (desk / "AI_kcMedicalResearch_CLI.lnk").write_text("keep", encoding="utf-8")
    (desk / "AI_kcMedicalResearch input.lnk").write_text("old", encoding="utf-8")
    ds.create_all(base, desk, platform="win32", run=_win_run([]))
    assert (desk / "other.lnk").read_text(encoding="utf-8") == "keep"
    assert (desk / "AI_kcMedicalResearch_CLI.lnk").read_text(encoding="utf-8") == "keep"
    assert (desk / "AI_kcMedicalResearch input.lnk").read_text(encoding="utf-8") == "new"


def test_mac_makes_a_command_file_and_links(tmp_path):
    ds = _ds()
    base, desk = _fake_app(tmp_path)
    links, calls = [], []

    def fake_link(src, dst):
        links.append((src, dst))
        Path(dst).write_text("link", encoding="utf-8")

    def fake_run(cmd, **kw):
        calls.append(cmd)
        return subprocess.CompletedProcess(cmd, 0, "true\n", "")

    results = ds.create_all(base, desk, platform="darwin", run=fake_run, link=fake_link)
    assert all(ok for _n, ok, _note in results), results
    text = (desk / "AI_kcMedicalResearch.command").read_text(encoding="utf-8")
    assert text.startswith("#!/bin/bash")
    assert "bash" in text and "Mac_kcMedicalResearch_CLI.sh" in text
    assert [Path(d).name for _s, d in links] == NAMES[1:]
    assert links[0][0] == str(base / "Readme" / "flashcard-help.html")
    assert len(calls) == 5 and all(c[0] == "osascript" for c in calls)
    assert calls[1][-2] == str(base / "assets" / "icon_readme.png")


def test_other_systems_make_nothing_and_say_why(tmp_path):
    ds = _ds()
    base, desk = _fake_app(tmp_path)
    results = ds.create_all(base, desk, platform="linux", run=_win_run([]))
    assert not any(ok for _n, ok, _note in results)
    assert all("Windows and macOS" in note for _n, _ok, note in results)
    assert list(desk.iterdir()) == []


def test_shortcuts_menu_shows_targets_and_asks_first(monkeypatch, tmp_path, capsys):
    la = _launcher()
    monkeypatch.setattr(la, "clear", lambda *a, **k: None)
    monkeypatch.setattr(la.desktop_shortcuts, "desktop_dir", lambda *a, **k: tmp_path)
    made = []
    monkeypatch.setattr(la.desktop_shortcuts, "create_all",
                        lambda *a, **k: made.append(a) or [("AI_kcMedicalResearch", True, "")])
    monkeypatch.setattr(la, "safe_input", lambda *a, **k: "n")
    la.shortcuts_menu()
    out = capsys.readouterr().out
    assert "flashcard-help.html" in out and str(tmp_path) in out
    assert made == []
    monkeypatch.setattr(la, "safe_input", lambda *a, **k: "y")
    la.shortcuts_menu()
    assert len(made) == 1 and made[0][1] == tmp_path


def test_module_is_stdlib_only():
    tree = ast.parse(_read("SOURCE_CODE/desktop_shortcuts.py"))
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            names.add((node.module or "").split(".")[0])
    assert names <= {"os", "shlex", "subprocess", "sys", "collections", "pathlib"}, names


def test_docs_name_setup_item_6():
    for rel in ("Readme/Setup_Instructions_for_Users.txt", "docs/project/PRD.md",
                "docs/project/architecture.md"):
        assert "6 Create desktop shortcuts" in _read(rel), rel
    assert '<span class="setup-item">Create desktop shortcuts</span>' in _read("Readme/flashcard-help.html")
