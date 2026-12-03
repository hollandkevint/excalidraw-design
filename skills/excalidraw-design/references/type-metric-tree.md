# Metric tree

**Best for:** decomposing one product or business outcome into the measurable drivers and levers that explain it. A metric tree is a model of the measurement logic, not a decorative hierarchy: every child should contribute to its parent through a stated formula or relationship.

## Layout conventions

- Put one North Star or outcome metric at the root, then branch into two to five driver levels. Use a parent shape for each metric and positioned connectors for the decomposition; do not rely on a layout template.
- Give each metric a stable `id`, a human label, its unit, direction (`higher-is-better` or `lower-is-better`), owner, and optional formula. Keep the hierarchy readable before adding annotations.
- Use a distinct shape or border for outcome, driver, input, guardrail, and lever. Use one accent for the outcome or the chosen intervention; do not accent every metric.
- If a metric has multiple parents, use a cross-reference connector rather than duplicating the metric. If the relationship is not causal or computational, label it as an assumption.
- Print exact values only when they are supplied and verified. For a numeric dashboard or time series, use the `dataviz` renderer and a chart type instead of pretending that node area or distance is a scale.

## JSON fields

The shared JSON spec has generic elements rather than a metric-tree schema. Put metric names, units, formulas, owners, and source notes in visible `text` labels or nearby shapes, then connect those elements with `line`/`arrow` primitives. The renderer turns that supported spec into Excalidraw, SVG, and structured HTML; do not add an unrecognized `metrics` or `relations` field. If a future CLI extension adds typed metadata, keep it optional and preserve a readable label in every output.

## Anti-patterns

- A tree with no formula, unit, owner, or source: it is an untestable list of aspirations.
- Treating correlation, influence, and arithmetic decomposition as the same edge.
- Encoding value by box size or connector length without a declared scale.
- Mixing outcome, input, and guardrail metrics at one level without labels.

## DPM lens

- **Question:** Which product outcome should move, through what measurable drivers, and where is the team able to pull a lever?
- **When to avoid:** Do not use it for an inventory of every KPI, a dashboard replacement, or a causal claim you cannot support. Use a bar/line chart for exact comparisons and a lineage map for provenance.
- **Common mistake:** Calling a list of metrics a tree while leaving the parent-child formula or direction implicit.

## Reference

This type is an excalidraw-design addition; the generic JSON contract is in [`spec.md`](../spec.md).

## Runnable example

[Open the example Diagram Spec](../examples/metric-tree.json).
