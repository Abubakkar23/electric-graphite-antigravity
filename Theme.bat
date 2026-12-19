@echo off
setlocal
rem Electric Graphite theme - apply or roll back, for Antigravity IDE or VS Code
where python >nul 2>&1
if errorlevel 1 goto nopython

echo ==============================================
echo   Electric Graphite theme
echo ==============================================
echo.
echo   Which IDE?
echo     1. Antigravity IDE
echo     2. VS Code
echo     3. Cancel
echo.
choice /c 123 /n /m "Press 1, 2 or 3: "
if errorlevel 3 goto end
if errorlevel 2 goto vscode
set "IDE=antigravity"
set "IDENAME=Antigravity IDE"
goto action
:vscode
set "IDE=vscode"
set "IDENAME=VS Code"
:action
echo.
echo   What do you want to do in %IDENAME%?
echo     1. Apply the theme
echo     2. Roll back to your earlier settings
echo     3. Cancel
echo.
choice /c 123 /n /m "Press 1, 2 or 3: "
if errorlevel 3 goto end
if errorlevel 2 goto rollback
set "ACTION=apply"
goto run
:rollback
set "ACTION=rollback"
:run
echo.
python -I "%~dp0apply_theme.py" %ACTION% %IDE%
echo.
pause
goto end
:nopython
echo Python was not found. Install Python 3, then run this file again.
pause
:end
endlocal
