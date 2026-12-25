---
name: edps-process-navigator
description: Build the Process Navigator - one self-contained HTML page that plays each process level in OrgDocument/orgModel as a scene for people who do not read sequence diagrams. Each collaboration diagram becomes a stage of game-style SVG figures (actor as a person or a calling team, boundary as a front desk or device, control as a worker, entity as an object or document), played message by message with next/back controls, a caption, and the input or deliverable each step moves (entity Read is an input, Write/Update/Create a deliverable). Stepping into a decomposed control plays its sub-model's scene; stepping back returns to the parent. Covers every process in hierarchy-index.json plus the organization's domain model, opens from disk with no server, and links both ways with the Org Model Map. Use when the user wants a process explained or presented as a story, wants the navigator page built or refreshed after orgModel edits, or needs a walkthrough of one process level.
license: MIT
metadata:
  version: 0.2.0
  last-updated: "2026-12-24"
---

# Process Navigator

Play the orgModel's processes as scenes. Where the Org Model Map is the structural overview of every model, the navigator tells the story of one process level: who takes part, which messages pass between them, and which inputs and deliverables move at each step.

> **Status**: in development. The figure and icon set exists; the scene data builder and page builder are added in later versions. Until then the workflow below describes the intended commands.

## Inputs

- `OrgDocument/orgModel/hierarchy-index.json` and each process's `hierarchy-metadata.json`, written by `edps-hierarchy-management`. Every process the index lists is played, so a new process appears without changes here.
- Each model's `collaboration.md`: its participants, stereotypes and messages, in order, with `alt`/`opt`/`loop` blocks.
- The `domain-model.md` beside each collaboration diagram, and the organization's `OrgDocument/orgModel/domain-model.md`: the items (entities) shared by every process.

## Outputs

One self-contained HTML page (`process-navigator.html`) with the scene data embedded. It opens from disk with no server.

## How the orgModel Becomes a Scene

| Navigator | orgModel |
|---|---|
| Scene | One model's collaboration diagram, played message by message |
| Figure | A participant, drawn by stereotype and role: a person actor as a person, a calling parent process as a team or office, a boundary as a front desk or device, a control as a worker, an entity as an object or document |
| Step | One message, with its sender, receiver and caption |
| Item | An entity message: `Read X` is an input coming from X; `Write X`, `Update X` and `Create X` are deliverables going into X. Each item is drawn with its entity's icon |
| Level change | Stepping into a decomposed control plays its sub-model's scene; stepping back returns to the parent |

The models are read as they are; the navigator never changes them.

## Figures and Icons

[assets/navigator-figures.js](assets/navigator-figures.js) holds the whole drawing set as pure functions that return SVG markup (no DOM; tested with Node by `scripts/test_figures.py`). Colours are CSS custom properties with fallbacks, so the page's light and dark tokens apply.

| Function | Draws |
|---|---|
| `figure(kind, icon)` | A participant standing on the floor at (0, 0): `person`, `team`, `boundary`, `control` or `entity` (with its item icon on top) |
| `iconKind(name)` | The item icon for an entity, chosen from words in its name: `page`, `report`, `list`, `ticket`, `folder`, `skill`, `document` or `diagram`; `document` when nothing matches |
| `icon(kind)` | An item icon in a 24-unit square |
| `itemBadge(icon, role)` | An item on the move: `in` (input) in a circle, `out` (deliverable) in a square with a + tab, `carry` (brought back by a reply) in a dashed square. The shapes differ, so colour is never the only cue |
| `messageToken(kind)` | A message that moves no item: `request` or `reply` |
| `newBadge()`, `stepInsideSign()` | The badge on an entity that has received a deliverable; the sign over a control with its own sub-model |

Tokens the page defines: `--actor`, `--team`, `--desk`, `--worker`, `--entity`, `--skin`, `--dark`, `--glass`, `--paper`, `--panel`, `--ink`, `--input`, `--deliv`, `--on-deliv`.

## Workflow

### 1. Build the page

```bash
python3 .github/skills/edps-process-navigator/scripts/build_navigator_page.py --out "<folder>/process-navigator.html"
```

### 2. Gate

```bash
python3 .github/skills/edps-workflow-orchestrator/scripts/run_gate.py edps-process-navigator \
    --project "OrgDocument/projects/[NN] - [Project Name]"
```

The gate looks for a `process-navigator.html` under the project's `artifacts/`.

## Integration

**Upstream**: `edps-hierarchy-management` (metadata and index), `edps-diagram-generatecollaboration`, `edps-orgmodel-update` and `edps-documentation-automation` (they write the diagrams and domain models it reads)

**Related**: `edps-org-model-map` — the map is the overview, the navigator the story; each page links to the other.
