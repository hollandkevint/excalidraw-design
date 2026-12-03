# Decision map

**Best for:** making a consequential product or data decision explicit through a
decision → metric → data source → owner chain. The decision map shows why the
metric matters, which source supports it, and who is accountable for the next
action. It is a reasoning map, not a generic flowchart or a scorecard.

## Layout conventions

- Put the decision statement near the top or left. Connect it to the metric it is meant to move, then to the data source that measures the metric, and finally to the accountable owner. Use generic positioned shapes and connectors from the JSON spec.
- Give every decision, metric, data source, and owner a stable element ID and a relationship label. Label uncertainty, confidence, assumptions, and open questions rather than hiding them in prose.
- Use a diamond only for an actual branch. Use rectangles for decisions and metrics, source cards for datasets or instruments, and an owner shape for the accountable team or person. Use one accent for the decision or selected path.
- If scores are supplied, include the criteria, weights, scale, and source. Exact scoring, ranking, and sensitivity analysis belong to the `dataviz` renderer; the map shows the chain from decision to accountable action.
- Make the final action and review date visible. A decision without an owner or revisit condition is an unresolved discussion.

## JSON fields

The shared JSON spec has generic elements rather than a decision-map schema. Put the decision, metric, data source, owner, confidence, and open questions in visible `text` labels or nearby shapes. Use supported `line`/`arrow` elements for the decision → metric → source → owner chain and label each relationship. Do not add unrecognized `decision`, `metric`, `dataSource`, or `owner` fields; the renderer emits Excalidraw, SVG, and structured HTML while retaining the same IDs and relationships.

## Anti-patterns

- A decision map that lists options but does not connect the decision to a metric, source, and owner.
- Treating an opinion as a metric or data source without labeling it.
- Hiding a disconfirming source or metric because it makes the selected path less tidy.
- Turning a weighted decision table into a decorative flowchart and losing the calculation.

## DPM lens

- **Question:** Which decision leads to which metric, data source, and accountable owner?
- **When to avoid:** Do not use it for a routine process, a pure metric comparison, or an uncontrolled brainstorm. Use flowchart, dataviz, or a notes/table artefact instead.
- **Common mistake:** Drawing the chosen answer as if it were already validated, while leaving the metric definition, source quality, and owner invisible.

## Reference

This type is an excalidraw-design addition; the generic JSON contract is in [`spec.md`](../spec.md).

## Runnable example

[Open the example Diagram Spec](../examples/decision-map.json).
