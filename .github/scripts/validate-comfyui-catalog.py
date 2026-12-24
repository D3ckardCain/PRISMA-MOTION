from pathlib import Path
import json
import re
import sys

root = Path(__file__).resolve().parents[2]
workflow_dir = root / "workflows" / "comfyui"
catalog = root / "docs" / "COMFYUI_WORKFLOW_CATALOG.md"
files = sorted(workflow_dir.rglob("*.json"))
errors = []
for path in files:
    try:
        with path.open("r", encoding="utf-8-sig") as handle:
            json.load(handle)
    except Exception as exc:
        errors.append(f"{path.relative_to(root)}: {exc}")

text = catalog.read_text(encoding="utf-8-sig")
match = re.search(r"Se encontraron y ordenaron \*\*(\d+) JSON\*\*", text)
if not match:
    errors.append("catalog: missing workflow JSON count")
elif int(match.group(1)) != len(files):
    errors.append(f"catalog says {match.group(1)} JSON; found {len(files)}")

if errors:
    print("ComfyUI catalog validation failed:")
    print("\n".join(f"- {item}" for item in errors))
    sys.exit(1)

print(f"Validated {len(files)} ComfyUI workflow JSON files; catalog count matches.")
