<!-- diagram-design-profile
name: KH
slug: kh
source-url: none
created: 2026-12-02
updated: 2026-12-02
notes: excalidraw-design preset
-->

# Style Guide

### Semantic roles

| Role | Purpose | Light | Dark |
|---|---|---|---|
| `paper` | Paper | `#ffffff` | `#202a36` |
| `paper-2` | Paper 2 | `#f3f3f3` | `#2b2b2b` |
| `ink` | Ink | `#151515` | `#fafafa` |
| `ink-strong` | Ink strong | `#111111` | `#fafafa` |
| `muted` | Muted | `#4f4f4f` | `#cccccc` |
| `soft` | Soft | `#606060` | `#bbbbbb` |
| `rule` | Rule | `#dce3ea` | `#405064` |
| `rule-solid` | Rule solid | `#bfcbd6` | `#718499` |
| `accent` | Accent | `#d6300f` | `#ff785b` |
| `accent-tint` | Accent tint | `#fff0eb` | `#4b2b25` |
| `link` | Link | `#d6300f` | `#ff785b` |
| `success` | Success | `#226754` | `#8bd2b7` |
| `warning` | Warning | `#8b500a` | `#ffce85` |
| `danger` | Danger | `#9e3126` | `#ffada1` |

## Typography

| Role | Family | Size | Weight | Usage |
|---|---|---|---|---|
| `title` | Helvetica | 1.75rem | 400 | Page H1 |
| `node-name` | Helvetica | 12px | 600 | Human-readable labels |
| `sublabel` | Helvetica | 9px | 400 | Port, protocol, URL, field type |
| `eyebrow` | Helvetica | 7–8px | 500, tracked 0.18em, uppercase | Type tags, axis labels |
| `arrow-label` | Helvetica | 8px | 400, tracked 0.06em | Arrow annotations |
| `callout` | Helvetica | 14px | 400 | Editorial asides only |

### Font source

Font source: `system`

### Native scene

Excalidraw font: Helvetica
Excalidraw roughness: 0

## Node type → treatment

Semantic role combinations — reference these by name in type specs.

| Type | Fill | Stroke |
|---|---|---|
| `focal` (1–2 max) | `accent-tint` | `accent` |
| `backend` | `paper` | `ink` |
| `store` | `ink @ 0.05` | `muted` |
| `external` | `ink @ 0.03` | `ink @ 0.30` |
| `input` | `muted @ 0.10` | `soft` |
| `optional` | `ink @ 0.02` | `ink @ 0.20` dashed `4,3` |
| `security` | `accent @ 0.05` | `accent @ 0.50` dashed `4,4` |
