# Diagram Spec v1

A UTF-8 JSON object. Start with the [decision map](examples/decision-map.json) or choose a complete spec from the [examples directory](examples/).

| Field | Format |
|---|---|
| `version` | Integer `1`. |
| `type` | ID from [catalog.json](references/catalog.json). |
| `claim` | One sentence on a single line, up to 105 characters. Both renderers add it above the drawing. |
| `profile` | A lowercase profile slug. The default is `neutral`. |
| `mode` | `light` or `dark`. The default is `light`. |
| `elements` | Ordered back-to-front array. Use unique IDs with letters, digits, periods, hyphens and underscores. IDs begin with a letter or digit. |
| `groups` | Optional array of objects with an `id` and at least two existing IDs in `members`. Excalidraw uses these for selection. HTML preserves the individual layers. |
| `source` | Optional object with a public HTTPS `url` and `title`. Required for gallery examples. |

## Elements

- `rect`, `roundRect`, `ellipse` and `diamond` accept `x`, `y`, `width` and `height` in pixels. Use optional `label` for centered text that moves with its shape in Excalidraw. Use `\n` to control line breaks.
- `text` accepts the same bounds, `text`, optional `fontSize` from 12 to 48 pixels and `align` of `left`, `center` or `right`. Give each text element enough width and at least 1.25 times its font size per line.
- `line` and `arrow` use `points`, an array of absolute `[x, y]` positions. Add a waypoint at each turn. An arrow can name editable shape IDs in `from` and `to`. Place the endpoint at the shape perimeter. A `line` with three or more vertices can use `closed: true` and a fill to draw a polygon.
- `role`, `stroke` and `fill` take a semantic color role. Use `ink`, `muted`, `soft`, `paper`, `surface`, `accent`, `accent-tint`, `rule`, `rule-solid`, `link`, `success`, `warning`, `danger` or `transparent`. Set `strokeWidth` in pixels and `dash: true` for dashed borders.

Use horizontal and vertical segments in literal system and process flows when they clarify routing. Use diagonals, filled polygons and arcs approximated by points where the form calls for them. The checker catches invalid specs, likely label overflow and bound arrows that cut through unrelated labeled shapes. Inspect optical alignment, unlabeled route conflicts and meaning in the rendered result.

The scene stores native Excalidraw objects. The SVG uses live text. Paper HTML uses individually positioned text and shape layers, with inline SVG for paths and diamonds.
