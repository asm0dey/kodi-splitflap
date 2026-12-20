"""Import every module of one add-on, with Kodi's own modules stubbed.

Run on the oldest Python the add-on must support:
    uv run --no-project --python 3.8 python tools/check_imports.py <add-on dir>
"""
import importlib
import pathlib
import sys
from unittest.mock import MagicMock

root = pathlib.Path(sys.argv[1])
sys.path.insert(0, str(root))
for name in ("xbmc", "xbmcaddon", "xbmcvfs"):
    sys.modules[name] = MagicMock()
# A real class: screensaver.py subclasses it.
sys.modules["xbmcgui"] = MagicMock(WindowXMLDialog=object)

modules = sorted(root.rglob("*.py"))
if not modules:
    sys.exit(f"no modules found in {root}")
for path in modules:
    parts = path.relative_to(root).with_suffix("").parts
    importlib.import_module(".".join(p for p in parts if p != "__init__"))
print(f"{root}: {len(modules)} modules import on {sys.version.split()[0]}")
