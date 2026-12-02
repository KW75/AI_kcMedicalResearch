#!/bin/bash
# =============================================================================
#  Mac_kcMedicalResearch_CLI.sh
#  v3.0.0  |  Menu-driven CLI launcher (scripts/launcher.py)
#
#  Run with:  bash scripts/macos/Mac_kcMedicalResearch_CLI.sh
#  (Running via bash avoids zsh choking on '#' comment lines.)
#  Needs Python 3.11 exactly. Other Pythons are ignored and never changed.
# =============================================================================
set -uo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$PROJECT_DIR"

PY="$PROJECT_DIR/.venv/bin/python"
LAUNCHER="$PROJECT_DIR/scripts/launcher.py"
PY_URL="https://www.python.org/ftp/python/3.11.9/python-3.11.9-macos11.pkg"
IS311='import sys; raise SystemExit(0 if sys.version_info[:2]==(3,11) else 1)'
OTHERPY=""

echo ""
echo "  ============================================================"
echo "   AI kcMedical Research  |  CLI Launcher  |  v3.0.0"
echo "   Dr. Keith KW CHAN  |  https://kw75.github.io/Credential/"
echo "   Project: $PROJECT_DIR"
echo "  ============================================================"
echo ""

pause_close() {
    read -r -p "  Press Enter to CLOSE this window." _ || true
}

show_install_message() {
    echo ""
    echo "  ************************************************************"
    echo "   STOPPED: Python 3.11 was not found on this Mac."
    echo "  ************************************************************"
    if [ -n "$OTHERPY" ]; then
        echo "   Found Python $OTHERPY. This app ONLY works with Python 3.11."
        echo "   Keep Python $OTHERPY - install 3.11 next to it."
    fi
    echo "   Nothing was installed or changed."
    echo ""
    echo "   1. Your browser will now download the Python 3.11 installer:"
    echo "      $PY_URL"
    echo "   2. Open the downloaded file and click through Install."
    echo "   3. Start this app again."
    echo ""
    echo "   Do NOT use the big \"Download Python\" button on python.org."
    echo "   It installs the newest Python, which this app cannot use."
    echo "  ------------------------------------------------------------"
    echo ""
    open "$PY_URL" 2>/dev/null || true
}

# --- MOVED FOLDER? -----------------------------------------------------------
# pip and the other console scripts in .venv store the absolute path of the
# folder the venv was built in. After the app folder is moved or renamed they
# fail. pyvenv.cfg's "command" line records where the venv was built; if it
# is not this folder, offer a rebuild. The old tree is kept as .venv.old
# until the new one installs.
REBUILT=""

restore_old_venv() {
    if [ -n "$REBUILT" ]; then
        rm -rf "$PROJECT_DIR/.venv"
        mv "$PROJECT_DIR/.venv.old" "$PROJECT_DIR/.venv" \
            && echo "  Your previous app environment was restored."
    fi
}

CFG="$PROJECT_DIR/.venv/pyvenv.cfg"
if [ -f "$CFG" ]; then
    VENV_CMD="$(grep -i '^command *=' "$CFG" | head -n 1)"
    if [ -n "$VENV_CMD" ]; then
        case "$VENV_CMD" in
            *"$PROJECT_DIR/.venv"*) ;;
            *)
                echo "  ------------------------------------------------------------"
                echo "   This app folder was moved since setup."
                echo "   The app environment was built in: ${VENV_CMD##*-m venv }"
                echo "   Tools such as pip and pytest will not start until it is rebuilt."
                echo "  ------------------------------------------------------------"
                if [ -e "$PROJECT_DIR/.venv.old" ]; then
                    echo "  A previous rebuild left the folder .venv.old behind."
                    echo "  Delete .venv.old, or rename it back to .venv, then start again."
                    pause_close
                    exit 1
                fi
                ANS=""
                read -r -p "  Rebuild the app environment now? [Y/n] " ANS
                case "$ANS" in
                    [nN]|[nN][oO]) ;;
                    *)
                        mv "$PROJECT_DIR/.venv" "$PROJECT_DIR/.venv.old" || {
                            echo "  [ERROR] Could not rename .venv. Close other windows using it, then try again."
                            pause_close
                            exit 1
                        }
                        REBUILT=1
                        ;;
                esac
                ;;
        esac
    fi
fi

# --- WRONG PYTHON VERSION IN .venv? ------------------------------------------
# A .venv built with another Python (for example 3.15) cannot run the app.
# Rebuild it with 3.11. The old tree is kept as .venv.old until that works.
if [ -x "$PY" ] && ! "$PY" -c "$IS311" 2>/dev/null; then
    echo "  ------------------------------------------------------------"
    echo "   The app environment was not built with Python 3.11."
    echo "   This app works only with Python 3.11. Setting it up again."
    echo "  ------------------------------------------------------------"
    if [ -e "$PROJECT_DIR/.venv.old" ]; then
        echo "  A previous rebuild left the folder .venv.old behind."
        echo "  Delete .venv.old, then start again."
        pause_close
        exit 1
    fi
    mv "$PROJECT_DIR/.venv" "$PROJECT_DIR/.venv.old" || {
        echo "  [ERROR] Could not rename .venv. Close other windows using it, then try again."
        pause_close
        exit 1
    }
    REBUILT=1
fi

# --- CHECK / CREATE .venv ----------------------------------------------------
if [ ! -x "$PY" ]; then
    # Find a genuine python.org / non-conda Python 3.11.
    PYBIN=""
    for candidate in \
        /Library/Frameworks/Python.framework/Versions/3.11/bin/python3.11 \
        /usr/local/bin/python3.11 \
        /opt/homebrew/bin/python3.11 \
        python3.11; do
        found="$(command -v "$candidate" 2>/dev/null || true)"
        [ -z "$found" ] && continue
        case "$found" in *conda*|*anaconda*|*miniconda*) continue ;; esac
        if "$found" -c "$IS311" 2>/dev/null; then
            PYBIN="$found"; break
        fi
    done

    if [ -z "$PYBIN" ]; then
        # Name any other Python for the message. /usr/bin/python3 is skipped:
        # without Apple's developer tools it opens an install dialog.
        for other in \
            /Library/Frameworks/Python.framework/Versions/Current/bin/python3 \
            /usr/local/bin/python3 \
            /opt/homebrew/bin/python3; do
            if [ -x "$other" ]; then
                OTHERPY="$("$other" --version 2>/dev/null | awk '{print $2}')"
                [ -n "$OTHERPY" ] && break
            fi
        done
        restore_old_venv
        show_install_message
        pause_close
        exit 1
    fi

    echo "  Using Python: $PYBIN"
    echo ""
    if ! "$PYBIN" -m venv .venv; then
        echo "  [ERROR] Could not create the app environment."
        restore_old_venv
        pause_close
        exit 1
    fi

    echo "  Setting up, please wait - this can take a few minutes."
    echo "  The screen may look frozen. That is normal - do NOT close this window."
    echo ""
    "$PY" -m pip install --upgrade pip
    if ! "$PY" -m pip install -r requirements.txt; then
        echo ""
        echo "  [ERROR] Could not install the app's components."
        echo "  Check the internet connection and start the app again."
        if [ -n "$REBUILT" ]; then
            restore_old_venv
        else
            rm -rf "$PROJECT_DIR/.venv"
        fi
        pause_close
        exit 1
    fi
    if [ -n "$REBUILT" ]; then
        rm -rf "$PROJECT_DIR/.venv.old"
        echo "  Old app environment removed."
    fi
    echo ""
    echo "  Setup complete."
    echo ""
fi

# --- WARN IF .env MISSING ----------------------------------------------------
if [ ! -f "$PROJECT_DIR/.env" ]; then
    echo "  ------------------------------------------------------------"
    echo "   NOTE: no .env file found."
    echo "   Copy .env.example to .env - see"
    echo "   Readme/Setup_Instructions_for_Users.txt, Step 3."
    echo "   Free local AI or cloud AI keys: see"
    echo "   Readme/Setup_Instructions_for_Users.txt, Step 5."
    echo "   Data Analysis needs neither."
    echo "  ------------------------------------------------------------"
    echo ""
fi

# --- LAUNCH ------------------------------------------------------------------
"$PY" "$LAUNCHER" "$@"
RC=$?
echo ""
[ "$RC" -ne 0 ] && echo "  App exited with code $RC." || echo "  Session ended."
exit "$RC"
