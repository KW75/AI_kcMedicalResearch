@echo off
:: =============================================================================
::  AI_kcMedicalResearch_CLI.bat
::  v3.0.0  |  Menu-driven CLI Launcher (scripts\launcher.py)
::
::  Location: scripts\windows\   (resolves project root two levels up)
::  Needs Python 3.11 exactly. Other Pythons are ignored and never changed.
:: =============================================================================
setlocal EnableDelayedExpansion

chcp 65001 >nul 2>&1

:: --- 0. RESOLVE PROJECT ROOT -------------------------------------------------
set "SCRIPT_DIR=%~dp0"
if "!SCRIPT_DIR:~-1!"=="\" set "SCRIPT_DIR=!SCRIPT_DIR:~0,-1!"
set "PROJECT_DIR=!SCRIPT_DIR!\..\.."

pushd "!PROJECT_DIR!" 2>nul
if errorlevel 1 (
    echo ERROR: Cannot find project root from "!SCRIPT_DIR!".
    call :pause_close & exit /b 1
)
set "PROJECT_DIR=%CD%"
popd

title AI kcMedical Research - CLI - !PROJECT_DIR!
cd /d "!PROJECT_DIR!"

set "PY=!PROJECT_DIR!\.venv\Scripts\python.exe"
set "LAUNCHER=!PROJECT_DIR!\scripts\launcher.py"
set "PY_URL=https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe"

call :print_header

:: --- 1. GUARD: launcher present ----------------------------------------------
if not exist "!LAUNCHER!" (
    call :box_error "Launcher not found at scripts\launcher.py"
    call :pause_close & exit /b 1
)

:: --- 2a. MOVED FOLDER? -------------------------------------------------------
:: pip's .exe stub and the other console scripts in .venv store the absolute
:: path of the folder the venv was built in. After the app folder is moved
:: or renamed they fail ("Fatal error in launcher"). pyvenv.cfg's "command"
:: line records where the venv was built; if it is not this folder, offer a
:: rebuild. The old tree is kept as .venv.old until the new one installs.
set "VENV_CMD="
set "REBUILT="
if not exist "!PROJECT_DIR!\.venv\pyvenv.cfg" goto :venv_check_done
for /f "usebackq delims=" %%L in (`findstr /B /I /C:"command =" "!PROJECT_DIR!\.venv\pyvenv.cfg"`) do set "VENV_CMD=%%L"
if not defined VENV_CMD goto :venv_check_done
set "VENV_CHECK=!VENV_CMD:%PROJECT_DIR%\.venv=!"
if /I not "!VENV_CHECK!"=="!VENV_CMD!" goto :venv_check_done

echo   ------------------------------------------------------------
echo    This app folder was moved since setup.
echo    The app environment was built in: !VENV_CMD:*-m venv =!
echo    Tools such as pip and pytest will not start until it is rebuilt.
echo   ------------------------------------------------------------
if exist "!PROJECT_DIR!\.venv.old" (
    echo   A previous rebuild left the folder .venv.old behind.
    echo   Delete .venv.old, or rename it back to .venv, then start again.
    call :pause_close & exit /b 1
)
set "ANS="
set /p "ANS=  Rebuild the app environment now? [Y/n] "
if /I "!ANS!"=="n" goto :venv_check_done
if /I "!ANS!"=="no" goto :venv_check_done
ren "!PROJECT_DIR!\.venv" ".venv.old"
if errorlevel 1 (
    call :box_error "Could not rename .venv. Close VS Code and other windows using it, then try again."
    call :pause_close & exit /b 1
)
set "REBUILT=1"
:venv_check_done

:: --- 2b. WRONG PYTHON VERSION IN .venv? --------------------------------------
:: A .venv built with another Python (for example 3.15) cannot run the app.
:: Rebuild it with 3.11. The old tree is kept as .venv.old until that works.
if not exist "!PY!" goto :version_check_done
"!PY!" -c "import sys;sys.exit(0 if sys.version_info[:2]==(3,11) else 1)" >nul 2>&1
if not errorlevel 1 goto :version_check_done
echo   ------------------------------------------------------------
echo    The app environment was not built with Python 3.11.
echo    This app works only with Python 3.11. Setting it up again.
echo   ------------------------------------------------------------
if exist "!PROJECT_DIR!\.venv.old" (
    echo   A previous rebuild left the folder .venv.old behind.
    echo   Delete .venv.old, then start again.
    call :pause_close & exit /b 1
)
ren "!PROJECT_DIR!\.venv" ".venv.old"
if errorlevel 1 (
    call :box_error "Could not rename .venv. Close VS Code and other windows using it, then try again."
    call :pause_close & exit /b 1
)
set "REBUILT=1"
:version_check_done

:: --- 2c. CHECK / CREATE .venv ------------------------------------------------
if not exist "!PY!" (
    call :find_py311
    if not defined PY311 (
        call :install_message
        if defined REBUILT (
            ren "!PROJECT_DIR!\.venv.old" ".venv"
            echo   Your previous app environment was restored.
        )
        call :pause_close & exit /b 1
    )
    echo   Using Python: !PY311!
    echo.
    "!PY311!" -m venv .venv
    if !errorlevel! neq 0 (
        call :box_error "Could not create the app environment."
        if defined REBUILT (
            rmdir /s /q "!PROJECT_DIR!\.venv" 2>nul
            ren "!PROJECT_DIR!\.venv.old" ".venv"
            echo   Your previous app environment was restored.
        )
        call :pause_close & exit /b 1
    )

    echo   Setting up, please wait - this can take a few minutes.
    echo   The screen may look frozen. That is normal - do NOT close this window.
    echo.
    "!PY!" -m pip install --upgrade pip
    "!PY!" -m pip install -r requirements.txt
    if !errorlevel! neq 0 (
        call :box_error "Could not install the app's components. Check the internet connection and start again."
        rmdir /s /q "!PROJECT_DIR!\.venv" 2>nul
        if defined REBUILT (
            ren "!PROJECT_DIR!\.venv.old" ".venv"
            echo   Your previous app environment was restored.
        )
        call :pause_close & exit /b 1
    )
    if defined REBUILT (
        rmdir /s /q "!PROJECT_DIR!\.venv.old"
        echo   Old app environment removed.
    )
    echo.
    echo   Setup complete.
    echo.
)

:: --- 3. WARN IF .env MISSING -------------------------------------------------
if not exist "!PROJECT_DIR!\.env" (
    echo   ------------------------------------------------------------
    echo    NOTE: no .env file found.
    echo    Copy .env.example to .env - see Readme\Setup_Instructions_for_Users.txt, Step 3.
    echo    Free local AI or cloud AI keys: Readme\Setup_Instructions_for_Users.txt, Step 5
    echo    Data Analysis needs neither.
    echo   ------------------------------------------------------------
    echo.
)

:: --- 4. LAUNCH ---------------------------------------------------------------
echo   ------------------------------------------------------------
echo    Starting the app menu
echo    Startup : a few seconds while things load - please wait
echo    Stop    : Ctrl+C inside a session returns to the menu
echo   ------------------------------------------------------------
echo.

"!PY!" "!LAUNCHER!"
set "RC=!errorlevel!"

echo.
if !RC! neq 0 ( call :box_error "App exited with code !RC!" ) else ( echo   Session ended. )
echo.
call :pause_close
exit /b !RC!


:: =============================================================================
::  SUBROUTINES
:: =============================================================================

:print_header
echo.
echo   ============================================================
echo    AI kcMedical Research  ^|  CLI Launcher  ^|  v3.0.0
echo    Dr. Keith KW CHAN  ^|  https://kw75.github.io/Credential/
echo   ============================================================
echo    Project : !PROJECT_DIR!
echo   ============================================================
echo.
goto :eof

:find_py311
:: Find a genuine Python 3.11. Every candidate is run and must report 3.11.
:: Skipped: conda/anaconda, the Microsoft Store stub (WindowsApps) and the
:: Python install manager's alias (\Python\bin\), which can silently install
:: the newest Python when run. The first other version seen is kept in
:: OTHERPY for the message.
set "PY311="
set "OTHERPY="
set "CAND="
for /f "delims=" %%P in ('py -3.11 -c "import sys;print(sys.executable)" 2^>nul') do set "CAND=%%P"
if defined CAND call :try_py "!CAND!"
if not defined PY311 call :try_py "%LOCALAPPDATA%\Programs\Python\Python311\python.exe"
if not defined PY311 call :try_py "%ProgramFiles%\Python311\python.exe"
if not defined PY311 call :try_py "%LOCALAPPDATA%\Python\pythoncore-3.11-64\python.exe"
if not defined PY311 call :try_py "C:\Python311\python.exe"
if not defined PY311 for /f "delims=" %%P in ('where python 2^>nul') do if not defined PY311 call :try_py "%%P"
goto :eof

:try_py
if "%~1"=="" goto :eof
if not exist "%~1" goto :eof
echo "%~1" | find /i "conda" >nul && goto :eof
echo "%~1" | find /i "\WindowsApps\" >nul && goto :eof
echo "%~1" | find /i "\Python\bin\" >nul && goto :eof
"%~1" -c "import sys;sys.exit(0 if sys.version_info[:2]==(3,11) else 1)" >nul 2>&1
if errorlevel 1 goto :try_py_other
set "PY311=%~1"
goto :eof
:try_py_other
if not defined OTHERPY for /f "tokens=2" %%V in ('call "%~1" --version 2^>nul') do set "OTHERPY=%%V"
goto :eof

:install_message
echo.
echo   ************************************************************
echo    STOPPED: Python 3.11 was not found on this computer.
echo   ************************************************************
if defined OTHERPY echo    Found Python !OTHERPY!. This app ONLY works with Python 3.11.
if defined OTHERPY echo    Keep Python !OTHERPY! - install 3.11 next to it.
echo    Nothing was installed or changed.
echo.
echo    1. Your browser will now download the Python 3.11 installer:
echo       !PY_URL!
echo    2. Open the downloaded file  python-3.11.9-amd64.exe
echo    3. Click "Install Now".
echo    4. Start this app again.
echo.
echo    Do NOT use the big "Download Python" button on python.org.
echo    It installs the newest Python, which this app cannot use.
echo   ------------------------------------------------------------
echo.
start "" "!PY_URL!"
goto :eof

:box_error
echo.
echo   ************************************************************
echo    ERROR: %~1
echo   ************************************************************
echo.
goto :eof

:pause_close
echo   Press any key to CLOSE this window.
pause >nul
goto :eof
