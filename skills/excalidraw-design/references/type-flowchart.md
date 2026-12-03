# Flowchart

> **Excalidraw-design authoring note.** This reference supplies semantic and editorial guidance ported from the MIT-licensed upstream. Author a JSON scene per [`spec.md`](../spec.md), then render generic positioned primitives to Excalidraw, SVG, and structured HTML. Do not copy an upstream HTML snippet as a layout template. Preserve pinned formulas only as upstream design references; the renderer does not read their `data-*` attributes or verifier scripts. Keep exact values visible in supported labels or source notes, route exact chart values through `dataviz`, and do not add fields that `spec.md` does not define.

**Best for:** decision logic, algorithms, user-facing branching flows ("Should I…?"), onboarding routing, support-triage trees.

**Not this type:** people and paperwork moving through an administrative procedure, with handoffs, delays, inspections and filing → **Procedure chart** (`type-procedure-chart.md`). There a diamond means *inspection*; here it means *decision*. Never mix the two meanings in one legend.

## Layout conventions
- Shape carries type, not color:
  - **Oval** (`rx=20`) — start / end
  - **Rectangle** (`rx=6`) — step / action
  - **Diamond** — decision (≤3 exits)
  - **Small filled ink dot** (`r=4`) — merge point where branches rejoin
- Flow runs top→down. From a diamond, conventional exits: Yes to the right, No below — but label every outgoing arrow regardless.
- Use coral on the happy path *or* on the single most consequential decision — never on every decision.
- If two arrows must cross, use a small arc jump on one so the crossing is readable.

## Anti-patterns
- Using fill color to signal node type (shape does that).
- Decision diamond with 4+ exits — refactor into nested diamonds.
- Unlabeled decision branches.

## Examples
- `assets/example-flowchart.html` — minimal light
- `assets/example-flowchart-dark.html` — minimal dark
- `assets/example-flowchart-full.html` — full editorial

## Runnable example

[Open the example Diagram Spec](../examples/flowchart.json).
