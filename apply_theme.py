"""Apply or roll back the Electric Graphite theme.

Usage: python apply_theme.py apply|rollback antigravity|vscode

The backup is only taken when the theme is not already applied, so a rollback
always returns to the settings you had before.
"""
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
APPDATA = os.environ.get("APPDATA", "")
LOCAL = os.environ.get("LOCALAPPDATA", "")
PROGRAMS = os.environ.get("ProgramFiles", "")

IDES = {
    "antigravity": {
        "name": "Antigravity IDE",
        "settings": os.path.join(APPDATA, "Antigravity IDE", "User", "settings.json"),
        "cli": [os.path.join(LOCAL, "Programs", "Antigravity IDE", "bin", "antigravity-ide.cmd")],
    },
    "vscode": {
        "name": "VS Code",
        "settings": os.path.join(APPDATA, "Code", "User", "settings.json"),
        "cli": [os.path.join(LOCAL, "Programs", "Microsoft VS Code", "bin", "code.cmd"),
                os.path.join(PROGRAMS, "Microsoft VS Code", "bin", "code.cmd")],
    },
}


def load_settings(path):
    """Read settings.json, which may contain comments and trailing commas."""
    with open(path, encoding="utf-8-sig") as f:
        text = f.read()
    string = r'"(?:\\.|[^"\\])*"'
    text = re.sub(string + r"|//[^\n]*|/\*.*?\*/",
                  lambda m: m[0] if m[0].startswith('"') else "", text, flags=re.S)
    text = re.sub(string + r"|,(?=\s*[}\]])",
                  lambda m: m[0] if m[0].startswith('"') else "", text)
    return json.loads(text) if text.strip() else {}


def is_themed(current, theme):
    key = "workbench.colorCustomizations"
    return ("custom-ui-style.stylesheet" in current
            and current.get(key, {}).get("statusBar.background")
            == theme[key]["statusBar.background"])


def install_extensions(ide, theme):
    wanted = ["subframe7536.custom-ui-style"]
    if "charliermarsh.ruff" in json.dumps(theme):
        wanted.append("charliermarsh.ruff")
    cli = next((c for c in ide["cli"] if os.path.exists(c)), None)
    if not cli:
        print(f"  {ide['name']} command not found. Install these from the Extensions panel:",
              ", ".join(wanted))
        return
    for extension in wanted:
        print("  installing", extension, "...")
        result = subprocess.run([cli, "--install-extension", extension], capture_output=True)
        if result.returncode != 0:
            print("  could not install", extension, "- add it from the Extensions panel.")


def apply(ide):
    path = ide["settings"]
    backup = path + ".bak-before-graphite"
    with open(os.path.join(HERE, "electric_graphite.json"), encoding="utf-8-sig") as f:
        theme = json.load(f)

    os.makedirs(os.path.dirname(path), exist_ok=True)
    current = load_settings(path) if os.path.exists(path) else {}
    if not is_themed(current, theme):
        if os.path.exists(path):
            shutil.copy(path, backup)
        else:
            with open(backup, "w", encoding="utf-8") as f:
                f.write("{}")

    print(f"Applying Electric Graphite to {ide['name']}...")
    install_extensions(ide, theme)
    for key, value in theme.items():
        # merge one level deep, so your own "[python]" or terminal profiles are kept
        if isinstance(value, dict) and isinstance(current.get(key), dict):
            current[key] = {**current[key], **value}
        else:
            current[key] = value
    with open(path, "w", encoding="utf-8") as f:
        json.dump(current, f, indent=4)

    print()
    print(f"Done. Last step in {ide['name']} (first time, or after an IDE update):")
    print('  Ctrl+Shift+P  >  "Custom UI Style: Reload"  >  accept the restart.')
    print('  If a "corrupt installation" notice appears, choose "Don\'t show again".')


def rollback(ide):
    path = ide["settings"]
    backup = path + ".bak-before-graphite"
    if not os.path.exists(backup):
        print(f"No backup found for {ide['name']}, so the theme was not applied here by this tool.")
        print("Nothing was changed.")
        return
    shutil.copy(backup, path)
    print(f"Done. Your earlier {ide['name']} settings are restored.")
    print()
    print('To remove the rounded-UI patch as well, in the IDE press Ctrl+Shift+P and run')
    print('  "Custom UI Style: Rollback"')


if __name__ == "__main__":
    actions = {"apply": apply, "rollback": rollback}
    if len(sys.argv) != 3 or sys.argv[1] not in actions or sys.argv[2] not in IDES:
        sys.exit(__doc__)
    try:
        actions[sys.argv[1]](IDES[sys.argv[2]])
    except (OSError, ValueError) as error:
        sys.exit(f"Could not finish: {error}")
