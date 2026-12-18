"""Apply the Electric Graphite theme to Antigravity.

The backup is only taken when the theme is not already applied, so the
rollback always returns to your original (plain) settings.
"""
import json, os, shutil

here = os.path.dirname(os.path.abspath(__file__))
settings = os.path.join(os.environ["APPDATA"], "Antigravity IDE", "User", "settings.json")
theme = json.load(open(os.path.join(here, "electric_graphite.json"), encoding="utf8"))

current = {}
if os.path.exists(settings):
    current = json.load(open(settings, encoding="utf8"))
    if "workbench.colorCustomizations" not in current:
        shutil.copy(settings, settings + ".bak-before-graphite")
current.update(theme)
json.dump(current, open(settings, "w", encoding="utf8"), indent=4)
print("Electric Graphite applied. If nothing changes, reload Antigravity (Ctrl+Shift+P > Developer: Reload Window).")
