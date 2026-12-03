# Brand profiles

`neutral` and `kh` come with the skill. The KH preset uses white, near-black, Helvetica and `#d6300f` in light mode. Both presets have dark values.

The renderer reads `~/.diagram-design/profiles/<slug>.md` first, then falls back to its bundled preset. Use the same profile file with Diagram Design and Draw.io Design. To share the KH preset, copy the bundled `skills/excalidraw-design/profiles/kh.md` to that location if the file is absent. Select `"profile": "kh"` in a spec.

Copy a preset to start a custom profile. Use the shared Markdown metadata, the `### Semantic roles` table and the typography section. The renderer reads light and dark columns and converts RGBA colors to opaque colors against the profile paper. Keep the required `paper`, `ink` and `accent` tokens in both columns.

Optional settings are `Excalidraw font: Helvetica`, `Excalifont` or `Nunito` and `Excalidraw roughness: 0`, `1` or `2`. Flat previews use local system fonts and smooth strokes. Use the native scene for the exact Excalidraw font and roughness.

## Try a profile on the decision map

Run this from the repository root to render the decision map with the `kh`
profile. The script writes a copy of the spec in `build/`.

```bash
python3 - <<'PYTHON'
import json
from pathlib import Path

source = Path("skills/excalidraw-design/examples/decision-map.json")
spec = json.loads(source.read_text())
spec["profile"] = "kh"
output = Path("build/decision-map-kh.json")
output.parent.mkdir(exist_ok=True)
output.write_text(json.dumps(spec, indent=2), encoding="utf-8")
PYTHON
python3 skills/excalidraw-design/scripts/diagram.py render build/decision-map-kh.json --no-png --out-dir build
```

Open `build/decision-map-kh.svg` to compare its colors with the
[neutral example](gallery-assets/decision-map.svg). Open
`build/decision-map-kh.excalidraw` for the editable scene.
