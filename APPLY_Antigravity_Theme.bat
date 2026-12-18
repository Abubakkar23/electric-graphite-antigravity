@echo off
rem ============================================================
rem  Electric Graphite theme for Antigravity IDE
rem  Applies colours, fonts, editor options and the rounded-UI CSS.
rem  Undo anytime with ROLLBACK_Antigravity_Theme.bat (same folder).
rem ============================================================
set "AGY=%LOCALAPPDATA%\Programs\Antigravity IDE\bin\antigravity-ide.cmd"

echo [1/2] Making sure the Custom UI Style extension is installed...
if exist "%AGY%" (
  call "%AGY%" --install-extension subframe7536.custom-ui-style >nul 2>&1
) else (
  echo     Antigravity command not found - install "Custom UI Style" from the Extensions panel if the rounded look is missing.
)

echo [2/2] Applying theme settings...
python -I "%~dp0apply_theme.py"
if errorlevel 1 (
  echo.
  echo Something went wrong. Make sure Python is installed and try again.
  pause
  exit /b 1
)

echo.
echo Last step in Antigravity (only the first time, or after an Antigravity update):
echo   Ctrl+Shift+P  ^>  "Custom UI Style: Reload"  ^>  accept the restart.
echo   If a "corrupt installation" notice appears, choose "Don't show again".
pause
