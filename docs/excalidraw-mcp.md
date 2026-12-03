# Excalidraw MCP handoff

`excalidraw-design` and the official Excalidraw MCP app solve different parts
of the workflow:

- This repository validates a compact diagram spec and renders durable local
  files: `.excalidraw`, `.svg`, `.html`, and optional `.png`.
- [Excalidraw MCP App](https://github.com/excalidraw/excalidraw-mcp) renders
  a new interactive Excalidraw view in an MCP-capable client and can preserve
  widget checkpoints.

The MCP app is an optional handoff. The local renderer does not require it.

## Remote or local setup

The [official app README](https://github.com/excalidraw/excalidraw-mcp#readme)
currently lists this hosted endpoint:

```text
https://mcp.excalidraw.com
```

Add that URL as a remote MCP server only in a client where the user has chosen
to add a connector. For a local stdio server, use the upstream clone and build
it first:

```bash
git clone https://github.com/excalidraw/excalidraw-mcp.git
cd excalidraw-mcp
pnpm install
pnpm run build
```

Then point the client at the compiled entry point (the upstream README shows
the platform-specific config file):

```json
{
  "mcpServers": {
    "excalidraw": {
      "command": "node",
      "args": ["/path/to/excalidraw-mcp/dist/index.js", "--stdio"]
    }
  }
}
```

The local source checkout used for a smoke comparison was an older clone of
the same MCP app. It is not the authority for endpoint or schema changes;
prefer the official repository's current README and `CLAUDE.md`.

## Tool inputs

The model-visible tools are intentionally small:

### `read_me`

Call this once before drawing. It takes no arguments and returns the element
format reference, color palette, sizing rules, and examples. It is read-only.

### `create_view`

Call it with one argument, `elements`, whose value is a JSON *string* holding
an array of standard Excalidraw elements:

```json
{
  "elements": "[{\"type\":\"rectangle\",\"id\":\"box-1\",\"x\":100,\"y\":100,\"width\":220,\"height\":90},{\"type\":\"text\",\"id\":\"box-1-label\",\"x\":150,\"y\":130,\"width\":120,\"height\":24,\"text\":\"Input\",\"fontSize\":20}]"
}
```

The string must contain valid JSON: no comments, no trailing commas, and
proper quoting. Call `read_me` first rather than guessing the element shape.
Use a `cameraUpdate` as the first element when the view needs a camera, keep
camera sizes at a 4:3 ratio, and keep IDs unique. `create_view` returns a
`checkpointId` in its text and structured content. It renders a new widget;
it is not a write to an existing local `.excalidraw` file or Paper canvas.

The normalized scene emitted by this repository is a complete `.excalidraw`
file object whose `elements` array is standard Excalidraw JSON. The official
MCP app documents that any `.excalidraw` file's `elements` array can be used as
the `create_view` input. The MCP app's `elements` field is still a serialized
string, not a nested JSON array. When handing off a generated scene, extract
its `elements` array and pass `JSON.stringify(elements)` as the string value.
Keep the original file as the durable artifact.

The current official server caps the serialized `elements` input at 5 MiB.
For a larger drawing, use the app's checkpoint flow to build it in smaller
increments rather than exceeding that limit.

Do not pass this repository's compact Diagram Spec directly. That input uses
editorial primitives such as `rect`, `roundRect`, `label`, `from`, and `to`;
render it first so the handoff contains native `rectangle`, `text`, and
`arrow` elements.

### Try the decision map

Generate the `create_view` argument from the [published decision map
scene](gallery-assets/decision-map.excalidraw). Run this from the repository root.

```bash
python3 - <<'PYTHON'
import json
from pathlib import Path

scene = json.loads(Path("docs/gallery-assets/decision-map.excalidraw").read_text())
print(json.dumps({"elements": json.dumps(scene["elements"])}))
PYTHON
```

Call `read_me` in your MCP client, then use the printed object as the
arguments to `create_view`. Verify that the widget shows the staffing rule and
its owner. Keep the original scene for local editing.

### App-only tools

The server also registers tools that the embedded widget calls; they are not
model-facing drawing commands:

| Tool | Input | Role |
|---|---|---|
| `export_to_excalidraw` | `{ "json": "<serialized Excalidraw JSON>" }` | Widget-side upload to `json.excalidraw.com`; returns a shareable URL. |
| `save_checkpoint` | `{ "id": "<checkpointId>", "data": "<serialized state>" }` | Persist a user's in-widget edits. |
| `read_checkpoint` | `{ "id": "<checkpointId>" }` | Restore widget state. |

`export_to_excalidraw`, `save_checkpoint`, and `read_checkpoint` have app-only
visibility in the upstream server. A model should not call them as if they
were ordinary drawing tools. Export also sends the scene to the external
Excalidraw service; treat it as a separate, user-visible external action.

## Editing a displayed view

To continue from a prior MCP view, start the next `elements` array with a
restore pseudo-element:

```json
[
  {"type":"restoreCheckpoint","id":"<checkpointId>"},
  {"type":"delete","ids":"old-box,old-arrow"},
  {"type":"rectangle","id":"replacement","x":100,"y":100,"width":220,"height":90}
]
```

The checkpoint includes user edits made in the widget. The `delete` entry is
applied before the new elements are appended. Never reuse an ID after deleting
it.

## Boundary and verification

There are three separate states:

1. **Local smoke:** `pnpm run build` in the MCP clone proves the local server
   compiles; `python3 .../diagram.py render ... --no-png` proves this
   repository's renderer emits files.
2. **Connector registration:** adding the hosted URL or local stdio config to a
   client proves the client has a configured server. Check the client's MCP
   tools list before calling `read_me`.
3. **Displayed/exported outcome:** `create_view` returning a checkpoint proves
   the client displayed a widget; an `export_to_excalidraw` result proves an
   external upload. Neither state proves a user's existing file or canvas was
   changed.

The default handoff from this skill remains a local artifact. Do not register
the remote connector, upload a scene, or edit a live canvas without the user's
explicit request. When a constrained host cannot run the MCP app or Chromium,
offer the standalone SVG, layered HTML, or editable `.excalidraw` scene.

## Source checks

The input shapes above were checked against the official repository's
`src/server.ts`, `CLAUDE.md`, and `manifest.json` (`read_me`, `create_view`,
and the app-only checkpoint/export tools). They are deliberately kept separate
from the renderer CLI so a local render remains useful even when no MCP client
is connected.
