"""Desktop shortcuts: launcher 10 Setup -> 6 Create desktop shortcuts.

Five shortcuts: the app, the Help page (Readme/flashcard-help.html) and the
input, reports and output folders. They point to this copy of the app, so
they work wherever it was unzipped; after moving the app folder, run Setup
-> 6 again. Only shortcuts with these five names are replaced.

Windows: .lnk files made by PowerShell (WScript.Shell); icons assets/*.ico.
macOS: a .command file starts the app; symbolic links open the Help page and
the folders; icons assets/*.png set with osascript (best effort).
Other systems: nothing is made; the paths are shown.
Stdlib only: the launcher imports this module.
"""
import os
import shlex
import subprocess
import sys
from collections import namedtuple
from pathlib import Path

PREFIX = "AI_kcMedicalResearch"
FOLDERS = ("input", "reports", "output")
Shortcut = namedtuple("Shortcut", "key name target icon")

# Paths reach PowerShell in environment variables, so no quoting is needed.
_PS_LNK = (
    "$s = (New-Object -ComObject WScript.Shell).CreateShortcut($env:KC_LNK); "
    "$s.TargetPath = $env:KC_TARGET; "
    "$s.WorkingDirectory = $env:KC_WORKDIR; "
    "if ($env:KC_ICON) { $s.IconLocation = $env:KC_ICON + ',0' }; "
    "$s.Save()"
)
_JXA_ICON = (
    "ObjC.import('AppKit'); function run(argv) { "
    "var img = $.NSImage.alloc.initWithContentsOfFile(argv[0]); "
    "return $.NSWorkspace.sharedWorkspace.setIconForFileOptions(img, argv[1], 0); }"
)


def _kind(platform=None):
    p = platform or sys.platform
    if p.startswith("win"):
        return "windows"
    if p == "darwin":
        return "mac"
    return "other"


def items(base, platform=None):
    """The five shortcuts for the app folder `base`."""
    base = Path(base)
    kind = _kind(platform)
    ext = ".ico" if kind == "windows" else ".png"
    if kind == "windows":
        app = base / "scripts" / "windows" / "AI_kcMedicalResearch_CLI.bat"
    else:
        app = base / "scripts" / "macos" / "Mac_kcMedicalResearch_CLI.sh"

    def icon(name):
        return base / "assets" / f"icon_{name}{ext}"

    out = [Shortcut("app", PREFIX, app, icon("AI_kcMedicalResearch")),
           Shortcut("help", f"{PREFIX} Help", base / "Readme" / "flashcard-help.html",
                    icon("readme"))]
    for folder in FOLDERS:
        out.append(Shortcut(folder, f"{PREFIX} {folder}", base / folder, icon(folder)))
    return out


def desktop_dir(platform=None, run=subprocess.run):
    """The Desktop folder; on Windows asked from Windows (follows OneDrive)."""
    if _kind(platform) == "windows":
        try:
            r = run(["powershell", "-NoProfile", "-Command",
                     "[Environment]::GetFolderPath('Desktop')"],
                    capture_output=True, text=True, errors="replace", timeout=60)
            path = (r.stdout or "").strip()
            if r.returncode == 0 and path:
                return Path(path)
        except (OSError, subprocess.SubprocessError):
            pass
    return Path.home() / "Desktop"


def shortcut_path(sc, desktop, platform=None):
    desktop = Path(desktop)
    if _kind(platform) == "windows":
        return desktop / f"{sc.name}.lnk"
    if sc.key == "app":
        return desktop / f"{sc.name}.command"
    return desktop / sc.name


def _last_line(*texts):
    for text in texts:
        lines = [l.strip() for l in (text or "").splitlines() if l.strip()]
        if lines:
            return lines[-1][:200]
    return "PowerShell failed"


def _make_windows(sc, dest, run, link):
    icon = str(sc.icon) if sc.icon.is_file() else ""
    workdir = sc.target if sc.target.is_dir() else sc.target.parent
    env = dict(os.environ, KC_LNK=str(dest), KC_TARGET=str(sc.target),
               KC_WORKDIR=str(workdir), KC_ICON=icon)
    try:
        r = run(["powershell", "-NoProfile", "-Command", _PS_LNK], env=env,
                capture_output=True, text=True, errors="replace", timeout=60)
    except (OSError, subprocess.SubprocessError) as e:
        return False, f"PowerShell did not run ({type(e).__name__})"
    if r.returncode != 0 or not dest.exists():
        return False, _last_line(r.stderr, r.stdout)
    return True, "" if icon else "icon missing"


def _make_mac(sc, dest, run, link):
    try:
        if sc.key == "app":
            with open(dest, "w", encoding="utf-8", newline="\n") as fh:
                fh.write("#!/bin/bash\n")
                fh.write(f"exec bash {shlex.quote(str(sc.target))}\n")
            os.chmod(dest, 0o755)
        else:
            link(str(sc.target), str(dest))
    except OSError as e:
        return False, f"could not make it ({e.strerror or type(e).__name__})"
    if not sc.icon.is_file():
        return True, "icon missing"
    try:
        r = run(["osascript", "-l", "JavaScript", "-e", _JXA_ICON, str(sc.icon), str(dest)],
                capture_output=True, text=True, errors="replace", timeout=60)
        if r.returncode != 0 or (r.stdout or "").strip() != "true":
            return True, "icon not set"
    except (OSError, subprocess.SubprocessError):
        return True, "icon not set"
    return True, ""


def create_all(base, desktop, platform=None, run=subprocess.run, link=os.symlink):
    """Make the five shortcuts. Returns [(name, made, note)]."""
    kind = _kind(platform)
    desktop = Path(desktop)
    shortcuts = items(base, platform)
    if kind == "other":
        return [(sc.name, False, f"made on Windows and macOS only; open {sc.target}")
                for sc in shortcuts]
    if not desktop.is_dir():
        return [(sc.name, False, f"Desktop folder not found: {desktop}") for sc in shortcuts]
    maker = _make_windows if kind == "windows" else _make_mac
    results = []
    for sc in shortcuts:
        if sc.key in FOLDERS:
            try:
                sc.target.mkdir(parents=True, exist_ok=True)
            except OSError as e:
                results.append((sc.name, False, f"could not create {sc.target} ({e.strerror})"))
                continue
        if not sc.target.exists():
            results.append((sc.name, False, f"not found: {sc.target}"))
            continue
        dest = shortcut_path(sc, desktop, platform)
        if dest.is_dir() and not dest.is_symlink():
            results.append((sc.name, False, f"a folder named {dest.name} is on the Desktop; left as it is"))
            continue
        try:
            if dest.is_symlink() or dest.exists():
                dest.unlink()
        except OSError as e:
            results.append((sc.name, False, f"could not replace {dest.name} ({e.strerror})"))
            continue
        results.append((sc.name,) + maker(sc, dest, run, link))
    return results
