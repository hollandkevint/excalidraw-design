# Excalidraw Design

Editable diagrams for data product teams.

Use a decision map to show who acts when a metric crosses a threshold. Use a lineage diagram to trace a figure back to its source, or a metric tree to show which inputs can move an outcome. Each guide explains when to choose that diagram and what to leave out. The catalog includes 57 types and 17 guides for data product work. [Browse the gallery](docs/gallery.md).

Write one Diagram Spec and render it to an editable Excalidraw scene. Export PNG and SVG for a deck or document, or layered HTML for a Paper handoff.

![A decision map linking a staffing rule to its metric, data source and owner](docs/gallery-assets/decision-map.png)

The example maps a staffing decision from the trigger to the data source and the person who acts. [Decision map guide](skills/excalidraw-design/references/type-decision-map.md) · [Editable example](docs/gallery-assets/decision-map.excalidraw).

## Use it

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

Open `build/medallion.excalidraw` in Excalidraw or an editor with native scene support. Keep the spec if you need to regenerate exports. Data Product Operator routes requests for editorial diagrams here from its `data-storytelling` skill. For exact-scale charts, use `dataviz` or a plotting tool.

## Credits

The diagram vocabulary and design guidance come from [Cathryn Lavery's Diagram Design](https://github.com/cathrynlavery/diagram-design). The shared profile format, checker and packaging build on patterns from [Mitchell Stares's Draw.io Design](https://github.com/MitchStares/drawio-design). Licensed under [MIT](LICENSE).
