# Data lineage

**Best for:** showing where a data asset, metric, feature, or decision input came from, how it was transformed, and which products or consumers depend on it. Lineage is about provenance and impact, not a generic architecture overview.

## Layout conventions

- Arrange source, transformation, product, and consumer nodes in a clear left-to-right or top-to-bottom direction. Use generic positioned shapes and orthogonal connectors; a node's position is editorial, not computed by a hidden layout template.
- Give every node a stable `id`, `kind`, owner, and system-of-record label. Give every edge a stable `id`, `from`, `to`, transformation or contract text, and optional freshness or quality status.
- Put trust boundaries and data domains behind their nodes as labeled containers. Keep the path for the focal asset in the accent role; use muted edges for context.
- Preserve branching and fan-in. If a node is omitted, record the omission in an annotation or fidelity note rather than implying a direct connection.
- Exact freshness, volume, quality, or latency values belong in `dataviz` or a metric tree; lineage edges should not use thickness as an unlabelled quantitative scale.

## JSON fields

The shared JSON spec has generic elements rather than a lineage schema. Put asset type, owner, domain, source, timestamp, status, transformation, and contract text in visible `text` labels or nearby shapes. Connect those elements with supported `line`/`arrow` primitives and preserve IDs in the element order. Do not add unrecognized `nodes` or `edges` fields; the same supported JSON is rendered as Excalidraw elements, SVG, and structured HTML.

## Anti-patterns

- Drawing a direct source-to-consumer arrow when an unshown transformation exists.
- Using arrows to imply causality when the source only proves movement or dependency.
- Showing “last updated” without a timestamp, source, or confidence.
- Calling an architecture diagram lineage while omitting asset identity and transformations.

## DPM lens

- **Question:** Where did this metric or data product come from, what changed it, and what downstream decisions or users depend on it?
- **When to avoid:** Do not use lineage for a complete platform topology, an ownership chart, or a trend over time. Use architecture, org chart, or a dataviz chart respectively.
- **Common mistake:** Treating undocumented joins and transformations as clean, direct edges and thereby overstating confidence.

## Reference

This type is an excalidraw-design addition; the generic JSON contract is in [`spec.md`](../spec.md).

## Runnable example

[Open the example Diagram Spec](../examples/lineage.json).
