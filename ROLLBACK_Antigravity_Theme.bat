@echo off
rem Restores your Antigravity settings from before the Electric Graphite theme.
set "DIR=%APPDATA%\Antigravity IDE\User"
if not exist "%DIR%\settings.json.bak-before-graphite" (
  echo Backup file not found: %DIR%\settings.json.bak-before-graphite
  pause
  exit /b 1
)
copy /Y "%DIR%\settings.json.bak-before-graphite" "%DIR%\settings.json" >nul
echo Done. Your original Antigravity settings are restored.
echo.
echo If you also ran "Custom UI Style: Reload" (rounded tabs/explorer), finish the undo in Antigravity:
echo   Ctrl+Shift+P  ^>  "Custom UI Style: Rollback"   (removes the UI patch completely)
echo Otherwise: Ctrl+Shift+P  ^>  "Developer: Reload Window" if it does not change by itself.
pause
