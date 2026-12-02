# Upstream attribution and catalog provenance

The upstream type references in this skill are adapted from the MIT-licensed
[Cathryn Lavery `diagram-design` repository](https://github.com/cathrynlavery/diagram-design).
The pinned local source inspected for this port is:

- Source URL: `https://github.com/cathrynlavery/diagram-design`
- Pinned commit: `8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6`
- License: MIT, copyright 2025 Cathryn Lavery. The complete license is in the
  upstream `LICENSE` file.

## Port scope and counts

The pinned upstream contains **54** `references/type-*.md` files and declares
54 visual types in its skill guide. All 54 type references are present here,
with their semantic guidance and useful geometry/formulas retained. Upstream
SVG/HTML snippets, `data-*` attributes, verifier scripts, and motion controllers
are design references only. This skill's supported source of truth is the
repository-level [`spec.md`](spec.md): generic positioned Excalidraw elements
render to an editable scene, SVG, and structured HTML. Exact values must stay
visible and exact-scale charts should use `dataviz`.

Three local types extend the upstream catalog:

- `metric-tree` — product outcome, drivers, levers, formulas, and guardrails.
- `lineage` — asset provenance, transformations, contracts, and impact.
- `decision-map` — decision → metric → data source → owner, with the next action explicit.

The resulting [`catalog.json`](references/catalog.json)
has **57** entries: 54 ported upstream types plus these 3 additions. It marks
**17 DPM core types** and **14 chart-backed types**. The catalog's
`reference` values are filenames relative to its own `references/` directory;
the three local additions have no upstream reference.

## DPM core list

**DPM** means data and AI product management in this skill. The precise
`dpmCore: true` set is:

1. `architecture`
2. `data-flow`
3. `decision-map`
4. `dp-integration`
5. `dp-security-matrix`
6. `event-modeling`
7. `high-level`
8. `journey`
9. `lineage`
10. `medallion`
11. `metric-tree`
12. `process`
13. `requirement-traceability`
14. `sankey`
15. `service-blueprint`
16. `er`
17. `swimlane`

Each of these references has a local **DPM lens** with the decision/product
management question, when to avoid the type, and its common mistake. The same
questions are indexed in [`dpm-core.md`](references/dpm-core.md).

## Chart routing

`chart: true` identifies a type whose geometry can carry a declared quantitative
scale. Exact values, units, domains, and calculations still belong to the
`dataviz` path; the generic sketch renderer must not invent precision. Types
that are often used as sketches (quadrant, radar, polar, pyramid, and unit-grid)
may remain conceptual when values are absent. When a reader must compare exact
values, route the request to an exact-scale dataviz output and include the
labels/source note in the spec.

The full catalog, not this prose, is authoritative for the booleans and keys.
