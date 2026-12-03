# Tree / Hierarchy

> **Excalidraw-design authoring note.** This reference supplies semantic and editorial guidance ported from the MIT-licensed upstream. Author a JSON scene per [`spec.md`](../spec.md), then render generic positioned primitives to Excalidraw, SVG, and structured HTML. Do not copy an upstream HTML snippet as a layout template. Preserve pinned formulas only as upstream design references; the renderer does not read their `data-*` attributes or verifier scripts. Keep exact values visible in supported labels or source notes, route exact chart values through `dataviz`, and do not add fields that `spec.md` does not define.

**Best for:** org charts, dependency trees, taxonomy, file trees, decision breakdowns, skill trees. For hierarchical, ID-addressable block decomposition with per-block I/O, constraints, and implementation traceability, load [`semantic-patterns.md`](semantic-patterns.md) § Traceable block decomposition first — it specializes this layout without changing it.

## Layout conventions
- Root at top, children fan out below (or root at left, children to right).
- Nodes are small labeled rectangles (`rx=6`), `node-name` role 12px 600 name + optional `sublabel` role 9px. Width 120–180px, height 40–52px.
- **Connectors are orthogonal (elbow-style), never diagonal.** Parent drops a short vertical line, then a horizontal bus connects siblings, then each child has a short vertical drop into its top edge. 1px muted stroke.
- Leaf indicator: thinner stroke (0.8) or different fill — OR let terminal position do the work.
- Max depth: 4 (root + 3 tiers). Max breadth per level: 5.
- Coral on **one** node: root OR critical leaf. Not both.
- Draw connectors before nodes.

## Anti-patterns
- Tree 5+ levels deep on a single page (illegible — split).
- Nodes of wildly varying widths — pick 2 widths max.
- Diagonal connector lines.
- Skipped levels (parent connected to grandchild with no middle).
- Coral on root AND a leaf.

## Examples
- `assets/example-tree.html` — minimal light
- `assets/example-tree-dark.html` — minimal dark
- `assets/example-tree-full.html` — full editorial

## Runnable example

[Open the example Diagram Spec](../examples/tree.json).
