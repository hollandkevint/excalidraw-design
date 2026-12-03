# Timeline

> **Excalidraw-design authoring note.** This reference supplies semantic and editorial guidance ported from the MIT-licensed upstream. Author a JSON scene per [`spec.md`](../spec.md), then render generic positioned primitives to Excalidraw, SVG, and structured HTML. Do not copy an upstream HTML snippet as a layout template. Preserve pinned formulas only as upstream design references; the renderer does not read their `data-*` attributes or verifier scripts. Keep exact values visible in supported labels or source notes, route exact chart values through `dataviz`, and do not add fields that `spec.md` does not define.

**Best for:** release history, project milestones, incident timelines, roadmaps, changelog visualizations.

## Layout conventions
- Horizontal hairline baseline across the middle (`stroke-width=1`).
- Tick marks at time boundaries (quarters, months, sprints) with date labels below in the `arrow-label` role.
- Events: small filled circles (`r=4`) on the baseline. Labels alternate above and below to prevent collision, connected to the circle with a 1px hairline drop.
- Major milestones: `accent` circle (`r=6`) + bold `node-name`-role label.
- Time scale must be honest: if intervals are non-equal, space the circles non-equally. Don't fake linear spacing for aesthetics. Break the axis visibly if a region is too dense.

## Anti-patterns
- Equal-spacing events that aren't equally spaced in time.
- Missing axis labels ("what unit is this?").
- Crowded labels without vertical offset — illegible.

## Examples
- `assets/example-timeline.html` — minimal light
- `assets/example-timeline-dark.html` — minimal dark
- `assets/example-timeline-full.html` — full editorial

## Runnable example

[Open the example Diagram Spec](../examples/timeline.json).
