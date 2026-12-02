<!-- diagram-design-profile
name: Neutral
slug: neutral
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
| `paper-2` | Paper 2 | `#edf2f6` | `#2b3746` |
| `ink` | Ink | `#202a36` | `#f4f7fa` |
| `ink-strong` | Ink strong | `#111111` | `#f4f7fa` |
| `muted` | Muted | `#4f5d70` | `#bfcbd6` |
| `soft` | Soft | `#5b6b80` | `#a8b9ca` |
| `rule` | Rule | `#dce3ea` | `#405064` |
| `rule-solid` | Rule solid | `#bfcbd6` | `#718499` |
| `accent` | Accent | `#155d8c` | `#8dd0f4` |
| `accent-tint` | Accent tint | `#e3f1fa` | `#304c64` |
| `link` | Link | `#155d8c` | `#8dd0f4` |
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
