"""Apply or roll back the Electric Graphite theme.

Usage: python apply_theme.py apply|rollback antigravity|vscode

The backup is only taken when the theme is not already applied, so a rollback
always returns to the settings you had before.
"""
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
import zipfile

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


FONT_URL = "https://github.com/JetBrains/JetBrainsMono/releases/download/v2.304/JetBrainsMono-2.304.zip"
FONT_SHA256 = "6f6376c6ed2960ea8a963cd7387ec9d76e3f629125bc33d1fdcd7eb7012f7bbf"
FONT_FILES = {
    "JetBrainsMono-Regular.ttf": "JetBrains Mono Regular",
    "JetBrainsMono-Medium.ttf": "JetBrains Mono Medium",
    "JetBrainsMono-Bold.ttf": "JetBrains Mono Bold",
    "JetBrainsMono-Italic.ttf": "JetBrains Mono Italic",
    "JetBrainsMono-BoldItalic.ttf": "JetBrains Mono Bold Italic",
}


def install_font():
    """Install JetBrains Mono for the current Windows user (no admin needed)."""
    user_fonts = os.path.join(LOCAL, "Microsoft", "Windows", "Fonts")
    system_fonts = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts")
    if any(os.path.exists(os.path.join(d, "JetBrainsMono-Regular.ttf"))
           for d in (user_fonts, system_fonts)):
        print("  JetBrains Mono is already installed.")
        return
    if os.name != "nt":
        print("  Install the JetBrains Mono font by hand: https://www.jetbrains.com/lp/mono/")
        return
    import winreg

    print("  downloading JetBrains Mono ...")
    try:
        with urllib.request.urlopen(FONT_URL, timeout=120) as response:
            data = response.read()
        if hashlib.sha256(data).hexdigest() != FONT_SHA256:
            raise ValueError("the download did not match the expected checksum")
        os.makedirs(user_fonts, exist_ok=True)
        key_path = r"Software\Microsoft\Windows NT\CurrentVersion\Fonts"
        with zipfile.ZipFile(io.BytesIO(data)) as archive, \
                winreg.CreateKey(winreg.HKEY_CURRENT_USER, key_path) as key:
            for filename, title in FONT_FILES.items():
                target = os.path.join(user_fonts, filename)
                with open(target, "wb") as f:
                    f.write(archive.read("fonts/ttf/" + filename))
                winreg.SetValueEx(key, title + " (TrueType)", 0, winreg.REG_SZ, target)
        print("  JetBrains Mono installed. Close and reopen the IDE so it can see the font.")
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as error:
        print("  Could not install the font:", error)
        print("  Install it by hand: https://www.jetbrains.com/lp/mono/")


# Only what the look needs. Extensions you already have are left as they are.
EXTENSIONS = ["subframe7536.custom-ui-style", "pkief.material-icon-theme"]


def install_extensions(ide):
    wanted = EXTENSIONS
    cli = next((c for c in ide["cli"] if os.path.exists(c)), None)
    if not cli:
        print(f"  {ide['name']} command not found. Install these from the Extensions panel:")
        print("   ", ", ".join(wanted))
        return
    listed = subprocess.run([cli, "--list-extensions"], capture_output=True, text=True,
                            errors="ignore").stdout.lower().split()
    failed = []
    for number, extension in enumerate(wanted, 1):
        if extension.lower() in listed:
            continue
        print(f"  [{number}/{len(wanted)}] installing {extension} ...")
        result = subprocess.run([cli, "--install-extension", extension], capture_output=True)
        if result.returncode != 0:
            failed.append(extension)
    if failed:
        print("  Could not install (add from the Extensions panel if you want them):",
              ", ".join(failed))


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
    install_extensions(ide)
    install_font()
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
    print()
    print("If the file icons did not change: Ctrl+Shift+P  >  'Preferences: File Icon Theme'")
    print('  >  "Material Icon Theme".')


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
