# Paper handoff

The generated HTML gives Paper the text and shapes as individual layers. The standalone SVG is a fallback for applications that accept vector artwork.

## Try the decision map

Use the [published decision map HTML](gallery-assets/decision-map.html) or render the [decision map spec](../skills/excalidraw-design/examples/decision-map.json) with the [README command](../README.md#render-a-spec-locally).

1. Download or open the HTML file in a browser to review the layout. The example shows a staffing rule, its metric, the case event log, and the operations lead.
2. For a requested Paper handoff, call `get_guide` with `topic: paper-mcp-instructions`, then read the target file, page and artboard with `get_basic_info`. Use `get_font_family_info` before writing the first typographic styles.
3. Pass the content inside the generated HTML's `<body>` to `write_html`. Start with `mode: insert-children` and the target artboard. Keep the wrapper's pixel dimensions and position the visual groups within it as directed by the Paper guide.
4. Screenshot the artboard and check spacing, text, contrast, alignment and clipping. Finish with `finish_working_on_nodes`. Keep the Diagram Spec beside the exported files.

Paper may normalize CSS and SVG. If it cannot retain a layer from the HTML fragment, try the SVG as one vector layer. Use the native scene in Excalidraw for editing outside Paper. Local validation covers the file and its browser rendering. Confirm any canvas import in Paper itself. [Paper](https://paper.design/).
