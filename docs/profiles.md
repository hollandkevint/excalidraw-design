# Brand profiles

`neutral` and `kh` come with the skill. The KH preset uses white, near-black, Helvetica and `#d6300f` in light mode. Both presets have dark values.

The renderer reads `~/.diagram-design/profiles/<slug>.md` first, then falls back to its bundled preset. Use the same profile file with Diagram Design and Draw.io Design. To share the KH preset, copy the bundled `skills/excalidraw-design/profiles/kh.md` to that location if the file is absent. Select `"profile": "kh"` in a spec.

Copy a preset to start a custom profile. Use the shared Markdown metadata, the `### Semantic roles` table and the typography section. The renderer reads light and dark columns and converts RGBA colors to opaque colors against the profile paper. Keep the required `paper`, `ink` and `accent` tokens in both columns.

Optional settings are `Excalidraw font: Helvetica`, `Excalifont` or `Nunito` and `Excalidraw roughness: 0`, `1` or `2`. Flat previews use local system fonts and smooth strokes. Use the native scene for the exact Excalidraw font and roughness.
