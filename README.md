# Electric Graphite for Antigravity IDE and VS Code

A calm, modern dark theme for the Antigravity IDE and VS Code: charcoal panels, electric-blue accents, rounded tabs, a pill-style activity bar and explorer, and a cleaner sidebar.

## What you get
- Graphite colour palette for the editor, sidebar, tabs, terminal and status bar
- Code colours: violet keywords, mint strings, blue functions, amber numbers
- Rounded tabs, activity-bar pills and explorer rows (via the Custom UI Style extension)
- Outline and Timeline sections hidden, indent guides, sticky scroll, breadcrumbs, smooth scrolling
- JetBrains Mono as the code font (falls back to Cascadia Code or Consolas if not installed)
- A themed terminal: full 16-colour palette, thin blue cursor, pill-style panel tabs
- A **Command Prompt (.venv)** terminal profile: it activates `.venv` when the folder has one, and shows a compact prompt
  `(.venv) path: ` with no blank line above the first prompt or between commands
- What you type in the terminal is soft blue. Plain text printed by commands is blue too; programs that set their own colours keep them

## Install (Windows)
1. Download or clone this repository.
2. Double-click `Theme.bat`. Choose your IDE (**1** Antigravity IDE, **2** VS Code), then **1** to apply.
   It backs up your settings, installs what the look needs and applies the theme.
3. **Do not skip this:** in the IDE press `Ctrl+Shift+P`, run **Custom UI Style: Reload** and accept the restart. The rounded tabs, activity bar and explorer do not appear without it.
   The IDE may show a "corrupt installation" notice afterwards. That is expected with this extension; choose "Don't show again".
4. Close the IDE completely and open it again so it picks up the new font, then open a new terminal.

Requires Python 3 on your PATH.

## What gets installed
Only what the look needs: the [Custom UI Style](https://open-vsx.org/extension/subframe7536/custom-ui-style) and Material Icon Theme extensions, and the JetBrains Mono font. Anything you already have is left as it is, and no other extensions are added.
Rolling back restores your settings. It does not uninstall the extensions or the font.

## Undo
Double-click `Theme.bat`, choose the same IDE, then **2** to roll back. It restores the settings you had before applying.
To remove the rounded-UI patch completely, also run **Custom UI Style: Rollback** from the Command Palette.

## Notes and limits
- Windows only. The look has been checked in Antigravity IDE 1.107. VS Code support is new: applying and rolling back the settings is tested, but the appearance there has not been checked.
- Your settings file is rewritten when you apply, so comments in it are removed. Rollback restores the original file, comments included.
- Settings you change after applying are lost when you roll back.
- On macOS or Linux, copy the keys from `electric_graphite.json` into your own `settings.json` by hand.
- The rounded look is injected CSS. It targets standard VS Code element names, so an Antigravity update may change or break parts of it.
- The apply script keeps one backup per IDE (`settings.json.bak-before-graphite`) and does not overwrite it while the theme is on.
- Applying the theme also changes your default Windows terminal profile and editor font, line height and minimap. Edit `electric_graphite.json` before applying if you want to keep yours.
- To avoid double activation, it turns off the Python extension's terminal auto-activation (`python.terminal.activateEnvironment` and `python-envs.terminal.autoActivationType`). It also turns off terminal sticky scroll, shell integration and persistent terminal sessions.
- The terminal prompt moves the cursor up one row before each prompt, so command output sits directly under the command. If you want the usual blank line between commands back, delete the `$E[A` part of the `PROMPT` values in `electric_graphite.json`.
- To keep typed text white, delete the last `$E[38;2;106;163;255m` colour code from the `PROMPT` values in `electric_graphite.json`.
- The terminal profile only exists for Windows Command Prompt. It does not affect PowerShell or Git Bash terminals.

## Credits
- [Custom UI Style](https://open-vsx.org/extension/subframe7536/custom-ui-style) by subframe7536 does the CSS injection.
- [JetBrains Mono](https://www.jetbrains.com/lp/mono/) by JetBrains, under the SIL Open Font License.

## License
MIT. See `LICENSE`.
