# Excalidraw Design

**A diagram reference library and agent skill for Excalidraw.** Choose a diagram, edit the worked example, or give an AI agent the same guide and ask it to draw your version.

I like thinking in diagrams. Four boxes are still enough for me to get the arrows wrong. Start with what the diagram needs to explain.

## Find a diagram

| If you need to explain… | Read the guide | Try the example |
|---|---|---|
| Who adds a reviewer when cases are overdue | [Decision map](skills/excalidraw-design/references/type-decision-map.md) | [Preview](docs/gallery-assets/decision-map.png) · [Editable file](docs/gallery-assets/decision-map.excalidraw) |
| Which source tables feed the order-rate report | [Data lineage](skills/excalidraw-design/references/type-lineage.md) | [Preview](docs/gallery-assets/lineage.png) · [Editable file](docs/gallery-assets/lineage.excalidraw) |
| Which lever moves weekly self-serve answers, and who owns each driver | [Metric tree](skills/excalidraw-design/references/type-metric-tree.md) | [Preview](docs/gallery-assets/metric-tree.png) · [Editable file](docs/gallery-assets/metric-tree.excalidraw) |
| Where operations hands a triaged report to engineering | [Swimlane](skills/excalidraw-design/references/type-swimlane.md) | [Preview](docs/gallery-assets/swimlane.png) · [Editable file](docs/gallery-assets/swimlane.excalidraw) |

The [gallery](docs/gallery.md) covers 57 diagram types, including 17 core guides for data product work. Each entry links the guide, a worked example in four formats, the source JSON, and a published reference for the diagram form. Use a plotting tool when readers need to compare exact values.

## Open an example in Excalidraw

Download the [decision map scene](docs/gallery-assets/decision-map.excalidraw) from GitHub and open it in [Excalidraw](https://excalidraw.com/). Change the staffing rule, the source, or the owner right on the canvas. You can do this without installing the skill.

![Illustrative decision map. The operations lead adds a reviewer when more than 20 cases have been open for over 24 hours. The map names the case event log as the source.](docs/gallery-assets/decision-map.png)

## Give the guides to an agent

For example, install the plain skill in the project you're using with Codex. Start a new session after installing.

```bash
npx skills add hollandkevint/excalidraw-design --skill excalidraw-design -a codex -y
```

The [install guide](docs/install.md) has commands for Claude Code, Codex plugins, Gemini CLI, and the Claude.ai ZIP. Then give your agent a question and the facts the diagram should carry.

```text
Use Excalidraw Design to map when the operations lead adds a reviewer.
The lead acts when more than 20 cases have been open for over 24 hours.
The count comes from the case event log. This is an illustrative example.
Check the Diagram Spec and return it with an editable Excalidraw file and an SVG.
```

Compare the result with the [decision map guide](skills/excalidraw-design/references/type-decision-map.md) and [worked spec](skills/excalidraw-design/examples/decision-map.json). Check that the rule, source, and owner are all visible.

## Render a spec locally

A [Diagram Spec](skills/excalidraw-design/spec.md) is the JSON source you can keep and rerender. From a terminal with Git and Python 3.10 or later, run the same decision map without a browser.

```bash
git clone https://github.com/hollandkevint/excalidraw-design.git
cd excalidraw-design
python3 skills/excalidraw-design/scripts/diagram.py check skills/excalidraw-design/examples/decision-map.json
python3 skills/excalidraw-design/scripts/diagram.py render skills/excalidraw-design/examples/decision-map.json --no-png --out-dir build
```

Expect `decision-map.excalidraw`, `decision-map.svg`, and `decision-map.html` in `build/`. With Chromium or Chrome installed, remove `--no-png` to generate the PNG too. Edit the JSON and rerun the command when you want matching exports. Canvas edits stay in the scene you save from Excalidraw.

| For this job | Decision map output |
|---|---|
| Edit the shapes, labels, and arrows | [Excalidraw scene](docs/gallery-assets/decision-map.excalidraw) |
| Drop an image into a slide or document | [PNG](docs/gallery-assets/decision-map.png) · [SVG](docs/gallery-assets/decision-map.svg) |
| Hand off text and shapes as layers | [HTML source](docs/gallery-assets/decision-map.html) · [Paper walkthrough](docs/paper.md) |
| Show it in a compatible agent's live Excalidraw view | [MCP walkthrough with the same scene](docs/excalidraw-mcp.md) |

To change the look, try the [brand profile example](docs/profiles.md#try-a-profile-on-the-decision-map). Data Product Operator can route diagram requests here through its [data storytelling skill](https://github.com/hollandkevint/data-product-operator/blob/main/skills/data-storytelling/SKILL.md).

## Credits

The diagram vocabulary and design guidance come from [Cathryn Lavery's Diagram Design](https://github.com/cathrynlavery/diagram-design). The shared profile format, checker, and packaging build on [Mitchell Stares's Draw.io Design](https://github.com/MitchStares/drawio-design). [MIT license](LICENSE).
