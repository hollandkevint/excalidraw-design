# Excalidraw Design

Editorial Excalidraw diagrams, with opinions for data product work.

Use one Diagram Spec to create an editable Excalidraw scene, a PNG or SVG for a document or deck, and layered HTML for Paper. The [type catalog](skills/excalidraw-design/references/catalog.json) covers 57 types, including 17 DPM Core guides for decisions, metric drivers, lineage and other data product work.

![A decision map linking a staffing rule to its metric, data source and owner](docs/gallery-assets/decision-map.png)

## Use it

- [Browse the verified examples](docs/gallery.md)
- [Install on your agent](docs/install.md)
- [Write a Diagram Spec](skills/excalidraw-design/spec.md)
- [Use a shared brand profile](docs/profiles.md)
- [Open in Paper](docs/paper.md) or [use a live Excalidraw canvas](docs/excalidraw-mcp.md)

In Claude Code, run `/plugin install excalidraw-design --marketplace hollandkevint/excalidraw-design`. The install guide covers Codex, Gemini CLI, the plain skill installer and the Claude.ai ZIP.

Try the medallion example from the repo root. Python 3.10+ is required. PNG export uses Chromium or Chrome.

```bash
python3 skills/excalidraw-design/scripts/diagram.py types
python3 skills/excalidraw-design/scripts/diagram.py check skills/excalidraw-design/examples/medallion.json
python3 skills/excalidraw-design/scripts/diagram.py render skills/excalidraw-design/examples/medallion.json --out-dir build
```

Open `build/medallion.excalidraw` in Excalidraw or an editor with native scene support. Keep the spec if you need to regenerate exports. Use the `consulting-slides` exhibit selector upstream when the diagram supports a slide title. For exact-scale charts, use `dataviz` or a plotting tool.

## Credits

The diagram vocabulary and design guidance come from [Cathryn Lavery's Diagram Design](https://github.com/cathrynlavery/diagram-design). The shared profile format, checker and packaging build on patterns from [Mitchell Stares's Draw.io Design](https://github.com/MitchStares/drawio-design). Licensed under [MIT](LICENSE).
