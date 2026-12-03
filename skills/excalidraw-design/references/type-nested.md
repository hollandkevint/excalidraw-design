# Nested Containment

> **Excalidraw-design authoring note.** This reference supplies semantic and editorial guidance ported from the MIT-licensed upstream. Author a JSON scene per [`spec.md`](../spec.md), then render generic positioned primitives to Excalidraw, SVG, and structured HTML. Do not copy an upstream HTML snippet as a layout template. Preserve pinned formulas only as upstream design references; the renderer does not read their `data-*` attributes or verifier scripts. Keep exact values visible in supported labels or source notes, route exact chart values through `dataviz`, and do not add fields that `spec.md` does not define.

**Best for:** hierarchy through containment — scope boundaries, trust zones, folder nesting, blast radius. Outer = broader, inner = more specific.

## Layout conventions
- 3–5 rounded rectangles (`rx=8`), nested with consistent inset padding (24–32px horizontal, 32–36px vertical recommended).
- Each level labeled at the top-left in the `eyebrow` role (7–8px, letter-spacing 0.14em). Labels sit on a paper-colored mask rect over the ring's top border.
- Stroke hierarchy: outer rings faint (`rgba(..,0.30–0.45)`), progressing to muted, to ink, to coral at the innermost focal.
- Fills step up in opacity from outer to inner: `rgba(..,0.015)` → `rgba(..,0.025)` → accent-tint on the innermost.
- Optional file-icon glyph (folded-corner rect) inside each level hints at scope content.
- Italic `callout`-role asides (see `references/primitive-annotation.md`) — 1–2 max.

## Anti-patterns
- More than 6 levels (information disappears inward).
- Irregular padding between levels — unaligned nesting looks accidental.
- Content inside rings that isn't part of the hierarchy — use a sibling diagram.
- Coral on multiple levels — hierarchy collapses.

## Examples
- `assets/example-nested.html` — minimal light
- `assets/example-nested-dark.html` — minimal dark
- `assets/example-nested-full.html` — full editorial

## Runnable example

[Open the example Diagram Spec](../examples/nested.json).
