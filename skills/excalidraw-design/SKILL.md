---
name: excalidraw-design
description: Create editorial diagrams, infographics and whiteboard sketches as editable Excalidraw scenes with PNG, SVG and Paper-ready HTML. Use for explaining systems, data flows, lineage, metrics, decision ownership, architecture, handoffs and other visual arguments.
---

# Excalidraw Design

1. Identify the audience, the decision or question they bring, and the one sentence the visual should support. For a deck, use the action title from the `consulting-slides` skill and start with its exhibit selector.
2. Choose a visual form from [the type catalog](references/catalog.json). Start with DPM Core for data product work. Open the runnable JSON example linked at the top of the selected guide. Use the rest of the guide for layout decisions. Use `dataviz` or an exact-scale plotting tool when the audience must read or compare measured values.
3. Block the focal object, reading path, boundaries and supporting evidence. Use arrows for relationships with a clear direction. Keep labels short and give them enough space. Use the accent for the part that carries the claim.
4. Author a [Diagram Spec](spec.md). Keep the source beside its derivatives so both editable surfaces can be rebuilt.
5. Run `python3 scripts/diagram.py check <spec.json>`, then `python3 scripts/diagram.py render <spec.json> --out-dir <output-directory>` using the script path relative to this skill. Chromium or Chrome supplies PNG. Pass `--no-png` on a host without a browser.
6. Inspect the rendered visual at its intended size. Check text fit, alignment, spacing, contrast, reading order, arrow direction and visual overlap. Open the native scene when the install supports it. Fix the spec and rerender.
7. Return the editable scene, requested derivatives, and the claim as alt text or a nearby description. For a complex diagram, also summarize the relationships. Cite sources and label hypothetical data.

For Paper, import the body fragment from the HTML artifact as positioned layers. For a live canvas, consult the official Excalidraw MCP tool instructions when the host exposes that connector. Keep remote sharing off unless requested.

For a quick sketch, choose the smallest visual structure and begin with three to seven elements that carry the claim. Use layers for containment, proximity for grouping, aligned lanes for repeated roles, and lines for relationships that must be explicit.
