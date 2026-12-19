# Electric Graphite for Antigravity IDE and VS Code

A calm dark theme with charcoal panels, electric-blue accents, rounded tabs and a matching terminal.
One `Theme.bat` applies it, and the same file rolls it back.

![Electric Graphite in Antigravity IDE: explorer, Python editor and themed terminal](images/screenshot.png)

*Antigravity IDE 1.107. Extra activity-bar and status-bar icons come from other extensions on the machine used for the screenshot; the theme does not install them.*

## Quick start (Windows)

You need [Python 3](https://www.python.org/downloads/) on your PATH.

```bat
git clone https://github.com/Abubakkar23/electric-graphite-antigravity.git
cd electric-graphite-antigravity
Theme.bat
```

No Git? Use **Code > Download ZIP** on this page, extract it, and double-click `Theme.bat`.

1. Choose your IDE: **1** Antigravity IDE or **2** VS Code.
2. Choose **1** to apply. Your settings are backed up first.
3. In the IDE press `Ctrl+Shift+P`, run **Custom UI Style: Reload** and accept the restart. **Do not skip this**, or the rounded tabs, activity bar and explorer will not appear.
4. Close the IDE completely, open it again so it picks up the font, and open a new terminal.

If the IDE then says the installation is "corrupt", that is expected with Custom UI Style. Choose "Don't show again".

## What you get

| Area | Change |
| --- | --- |
| Colours | Graphite editor, sidebar, tabs, panel and title bar with a blue status bar |
| Code | Violet keywords, mint strings, blue functions, amber numbers, italic grey comments |
| Layout | Rounded tabs, pill-style activity bar and explorer rows, Outline and Timeline hidden |
| Editor | JetBrains Mono, indent guides, sticky scroll, breadcrumbs, smooth scrolling |
| Icons | Material Icon Theme |
| Terminal | Matching 16-colour palette, thin blue cursor, pill-style panel tabs |
| Prompt | `(.venv) path: ` in Command Prompt, with `.venv` activated when the folder has one |

### Palette

| Role | Colour |
| --- | --- |
| Editor background | `#0f1114` |
| Panels | `#14171b` |
| Accent | `#4c8dff` |
| Strings and prompt path | `#7ee0c3` |
| Keywords | `#9b82ff` |

## What gets installed

Only what the look needs:

- [Custom UI Style](https://open-vsx.org/extension/subframe7536/custom-ui-style), for the rounded UI
- Material Icon Theme, for the file icons
- JetBrains Mono, for your Windows user only (no admin rights needed)

Anything you already have is left as it is.

**File icons did not change?** Press `Ctrl+Shift+P`, run **Preferences: File Icon Theme** and pick **Material Icon Theme**.

## Undo

Run `Theme.bat`, choose the same IDE, then **2** to roll back. It restores the settings you had before applying.

To remove the rounded-UI patch as well, run **Custom UI Style: Rollback** from the Command Palette. Rolling back does not uninstall the extensions or the font.

## Before you apply

- **Comments in `settings.json` are removed** when the theme is applied. Rollback restores the original file, comments included.
- **Settings you change after applying are lost** when you roll back.
- The theme changes your default Windows terminal profile, editor font, line height and minimap. Edit `electric_graphite.json` first if you want to keep yours.
- It turns off the Python extension's terminal auto-activation (the new terminal profile does that job), terminal sticky scroll, shell integration and persistent terminal sessions.
- The script keeps one backup per IDE (`settings.json.bak-before-graphite`) and does not overwrite it while the theme is on.

## Terminal tweaks

The prompt lives in the `PROMPT` values in `electric_graphite.json`.

- **Typed text is soft blue**, and so is plain output. To keep it white, delete the last `$E[38;2;106;163;255m` code.
- **There is no blank line between commands.** To get it back, delete the `$E[A` part.

The profile is for Command Prompt only. PowerShell and Git Bash are not affected.

## Compatibility

- Windows only. On macOS or Linux, copy the keys from `electric_graphite.json` into your `settings.json` by hand.
- The look has been checked in Antigravity IDE 1.107. In VS Code, applying and rolling back the settings is tested, but the appearance has not been checked.
- The rounded look is injected CSS, so an IDE update may change or break parts of it. Run **Custom UI Style: Reload** again after updating.

## Credits

- [Custom UI Style](https://open-vsx.org/extension/subframe7536/custom-ui-style) by subframe7536 does the CSS injection.
- [Material Icon Theme](https://github.com/material-extensions/vscode-material-icon-theme) provides the file icons.
- [JetBrains Mono](https://www.jetbrains.com/lp/mono/) by JetBrains, under the SIL Open Font License.

## License

MIT. See [LICENSE](LICENSE).
