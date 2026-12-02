# DPM core type guidance

Here, **DPM** means data and AI product management. These seventeen types are the
core decision surfaces for making a data product useful, trusted, adoptable,
and accountable. The list is deliberately small; `dpmCore` in `catalog.json`
is the machine-readable source of truth.

| Type | DPM question | When to avoid | Common mistake |
|---|---|---|---|
| `architecture` | Which systems and trust boundaries must exist for this product capability? | When the reader needs provenance, workflow, or ownership rather than topology. | Showing boxes and vendors without the user outcome, boundary, or data contract. |
| `data-flow` | Who produces, transforms, and consumes each datum, and where can a product promise fail? | When only static components or source-to-consumer provenance matter. | Treating an arrow as a complete data contract while omitting owner, type, or handoff. |
| `decision-map` | Which decision leads to which metric, data source, and accountable owner? | For routine procedures, a numeric comparison, or an unbounded brainstorm. | Drawing the chosen answer as validated while hiding the metric, source, assumptions, or owner. |
| `dp-integration` | Which source-to-platform-to-consumer contract makes this data product usable? | When the integration is not a data-platform topology or the reader needs a detailed schema. | Drawing a hub-and-spoke inventory without freshness, ownership, or consumer need. |
| `dp-security-matrix` | Who may access which component, under what control, and with what auditability? | When permissions are not the decision or a simple boundary is enough. | Using color as authorization while omitting deny states, policy owners, or conditions. |
| `er` | Which entities, fields, keys, and relationships must the data product make explicit? | When the question is a pipeline handoff or metric provenance rather than a data model. | Treating table names as a model while hiding cardinality, ownership, or grain. |
| `event-modeling` | Which commands, events, and read models support a durable workflow and its user outcome? | For a one-off pipeline, static schema, or timeline with no domain events. | Mixing commands, events, and projections as if they were interchangeable. |
| `high-level` | How do infrastructure layers support a reliable, discoverable, and usable data product? | When a single service path or detailed deployment is the real question. | Collapsing all platform capabilities into a glossy stack with no consumer path. |
| `journey` | What user outcome is blocked at each step, and what evidence should improve it? | When there is no identifiable user or the question is system lineage. | Describing feelings and touchpoints without the data need, outcome, or owner. |
| `lineage` | Where did this metric or data product come from, what changed it, and who depends on it? | For a complete platform topology, an ownership chart, or a trend. | Drawing direct source-to-consumer edges across undocumented transformations. |
| `medallion` | What quality, freshness, and access contract does each data tier offer? | When the system does not use tiered refinement or the issue is a single dataset. | Treating Bronze/Silver/Gold labels as quality proof without contracts or owners. |
| `metric-tree` | Which product outcome should move, through what measurable drivers, and where can a team pull a lever? | For an inventory of KPIs, a dashboard replacement, or unsupported causal claims. | Calling a list a tree while leaving formulas, direction, unit, or source implicit. |
| `process` | What is the end-to-end operating path, and where does a data handoff create product risk? | When the reader needs only a metric, lineage, or component topology. | Showing happy-path stages without exceptions, governance slots, or accountable handoffs. |
| `requirement-traceability` | Can every product requirement be traced to a design element and a verification result? | When requirements are exploratory or no stable IDs/evidence exist yet. | Linking IDs without showing gaps, ownership, or the test that would falsify the claim. |
| `sankey` | Where do users, volume, cost, or value split and merge, and where is loss visible? | For qualitative relationships or exact values that have not been reconciled. | Making band widths decorative or mixing units and time windows. |
| `service-blueprint` | Where does the customer experience rely on hidden data and service work? | For an internal architecture, a purely technical flow, or a journey with no service layers. | Showing frontstage touchpoints but omitting backstage owners, evidence, or failure recovery. |
| `swimlane` | Who owns each handoff, decision, and exception across the product workflow? | When there is one actor, no handoff, or the main story is data provenance. | Using lanes as decoration while leaving ownership and handoff boundaries ambiguous. |

## Authoring rule

Each core reference repeats its question in a local **DPM lens** section. Keep
that question visible in the JSON `claim` and cite supporting material in
`source` when the diagram is used for product review. A DPM label does not make a diagram decision-grade:
the scene still needs stable IDs, explicit sources, owners, uncertainty, and a
next action where applicable.
