---
name: edps-org-model-map
description: Build the Org Model Map data - one JSON document (map data format 2.2) listing the Organisation model and every process model, level, box boundary, business entity with its domain-model properties and owner, planned decomposition (as a placeholder), and class-diagram relationship in OrgDocument/orgModel - by running the bundled build_map_data.py over hierarchy-index.json, each hierarchy-metadata.json and the domain-model.md class diagrams, check it with map_format.py, and write the self-contained map page with build_map_page.py. Lists entities with no matching class and unreadable class-diagram lines as warnings. Use when the user wants the org model map built or refreshed after orgModel edits, wants to know which entities lack a domain-model class, or needs map data checked against the format.
license: MIT
metadata:
  version: 2.9.0
  last-updated: "2026-12-25"
---

# Org Model Map

Turn the orgModel into the data the Org Model Map page reads: models and their levels, the box boundaries in each collaboration diagram, the business entities in them with properties from the domain model, and the relationships between those entities.

## Inputs

- `OrgDocument/orgModel/hierarchy-index.json` (index 1.1) and each process's `hierarchy-metadata.json` (schema 1.3), written by `edps-hierarchy-management`. Model folders are named by number only, so every model's display name comes from the index, which takes it from the model's `main.md` heading (`# 02 - Order Handling Boundary` gives "Order Handling Boundary"). Refresh them first when the orgModel has changed:

  ```bash
  python3 .github/skills/edps-hierarchy-management/scripts/build_metadata.py --index OrgDocument/orgModel
  ```

- The `domain-model.md` beside each model's `collaboration.md`. Its Mermaid `classDiagram` blocks supply properties, operations and relationships.
- The organization's own `OrgDocument/orgModel/domain-model.md`, when present: organization master data (classes the `Organization` owns), drawn on the Organisation model and referenced by every process.

## Outputs

One JSON document in [map data format 2.2](references/map-data-format.md): `models`, `levels`, `boundaries`, `entities` (with their class owner; `Organization` for master data), `relationships`, `placeholders` (planned decompositions), `class_homes` (where each class is defined), `sources` and `warnings`. Arrays are sorted, so rebuilding an unchanged orgModel gives the same content apart from `generated_at`.

## Workflow

### 1. Build

```bash
python3 .github/skills/edps-org-model-map/scripts/build_map_data.py --out "<folder>/org-model-map-data.json"
```

| Option | Default | Meaning |
|---|---|---|
| `--orgmodel DIR` | `OrgDocument/orgModel` | orgModel folder |
| `--repo-root DIR` | two levels above `--orgmodel` | Paths in the output are relative to it |
| `--root-name NAME` | `Organisation` | Display name of the Level 0 model that holds every process |
| `--out FILE` | print to stdout | File to write. It is not rewritten when only `generated_at` would change |
| `--check` | off | Write nothing. Exit 1 when `--out` is missing or out of date |

The builder validates its result and exits 1 if the result breaks the format, so an invalid file is never written.

### 2. Read the warnings

Each warning is printed to stderr as `WARNING ...` and kept in the document's `warnings`:

| Warning | Meaning | What to do |
|---|---|---|
| `<entity>: no domain-model class named 'X' ...` | No class with the participant's alias anywhere in its process. The entity is shown without properties | Add class `X` to the domain model, or set the node's `domain_class` in `hierarchy-metadata.json` to an existing class |
| `<file>: could not read class-diagram line '...'` | A line in a `classDiagram` block is neither a class, member, relationship nor known Mermaid statement | Fix the line, or report it if it is valid Mermaid the parser does not know |
| `<relationship>: several entities share a class ...` | Two entities in one process have the same class, so the relationship is repeated with `@n` ids | Usually intended; otherwise give one entity a different `domain_class` |
| `<file>: listed in the index but missing` | The index is stale | Refresh the index (see Inputs) |

### 3. Build the page

```bash
python3 .github/skills/edps-org-model-map/scripts/build_map_page.py --out "<folder>/org-model-map.html"
```

Writes one self-contained HTML file (DD-008) with the map data embedded; it opens from disk with no server. It builds the data from `--orgmodel` (default `OrgDocument/orgModel`), or embeds an existing file with `--data FILE`. Invalid data is refused.

**After any orgModel edit, this is the whole update step:**

```bash
python3 .github/skills/edps-org-model-map/scripts/build_map_page.py --refresh --out "<folder>/org-model-map.html"
```

`--refresh` first runs `edps-hierarchy-management`'s build/refresh over every process and the orgModel index (`build_metadata.py --index`), then builds the page from the refreshed files. Without it, an entity added to a `collaboration.md` does not reach the page until the metadata is refreshed. If the refresh fails (invalid metadata, old folder naming), nothing is written and the exit code is 1. `--refresh` cannot be combined with `--data`.

**Linking with the Process Navigator.** The map opens on a model named in its address, `org-model-map.html#model=01/03` (the model's folder relative to the orgModel), and keeps the address in step with the focused model. When `edps-process-navigator`'s page (`process-navigator.html`) is beside `--out` at build time, a focused model shows **▶ Play in the navigator**, which opens its scene there (`process-navigator.html#scene=01/03`); `--navigator HREF` names another address and `--no-navigator` leaves the link out.

The page is assembled from [assets/org-model-map.html](assets/org-model-map.html), [assets/map-scene.js](assets/map-scene.js) (level overview, focused-model view with rings per DD-011, model tree rows, planned placeholders drawn as dashed outlines, owned entities drawn beneath their owner's icon, entity, line, ghost-chip and placeholder cards, cross-boundary highlighting, and class names and types in words; no DOM; tested with Node) and [assets/map-page.js](assets/map-page.js) (SVG rendering).

**Shapes and layout.** A model is a rounded rectangle: the focused model fills the view, and its rings (parent above, the other related models in a column on each side and, when the sides are full, a row below) are small rounded rectangles holding their names. Submodel icons and planned placeholders are small rounded rectangles too; entities are rectangles. The entities and icons of a box are placed in a grid chosen so that the lines between them are short and do not run through another item or cross each other; an entity with a line to a ring is placed towards it, and each ring sits on the side, and at the height, of the entities its lines start from. Lines run between the edges of their ends.

**One page per level.** `scripts/level_data.py` cuts the map data down to one model level ([level data format 3.0](references/level-data-format.md)): the model, its box boundaries and their entities, the child models drawn as icons, and every relationship of a drawn entity, whose far end at another level is drawn as that model's ring. `edps-model-navigation` writes it beside each level's map page; the page draws it with the same scripts in level mode.

### 4. Check a file

```bash
python3 .github/skills/edps-org-model-map/scripts/map_format.py "<folder>/org-model-map-data.json"
```

It checks shape, references, sorting and every derived field (levels, back-references, `cross_boundary`, `cross_model`, `linked_models`, `placed_under`). It reads format 2.2, 2.1 and 2.0.

### 5. Gate

```bash
python3 .github/skills/edps-workflow-orchestrator/scripts/run_gate.py edps-org-model-map \
    --project "OrgDocument/projects/[NN] - [Project Name]"
```

The gate looks for an `org-model-map-data.json` under the project's `artifacts/`.

## How orgModel Content Becomes Map Content

| Map | orgModel |
|---|---|
| Model | The single *Organisation* model (Level 0); a process (`root_process`, Level 1); or a participant node with `status: "decomposed"` (node `level` + 2) |
| Boundary | A `box ... end` block (`box_boundaries`) |
| Entity | A participant node with `type: "entity"`; actors, boundaries and controls are not drawn |
| Property, operation | Attributes and methods of the entity's class: `domain_class`, else the participant alias. Looked up in the entity's model's `domain-model.md`, then each ancestor's |
| Relationship | A class-diagram relationship with an entity's class at one or both ends, in the same process. Arrows are normalised so the source is the pointing, specialised or whole end |
| Placeholder | A control node with `disposition: "planned"` (schema 1.4), drawn as a dashed outline where its sub-model will be. Leaf-by-decision, out-of-scope and unrecorded controls are not drawn |
| Entity owner | The `Owner` column of the model's `domain-model.md` (`domain_classes`, schema 1.4). An entity owned by a decomposed control is drawn beneath that submodel's icon; one owned by a planned control, beneath its placeholder |

Full field definitions, IDs and an example: [references/map-data-format.md](references/map-data-format.md).

## Quality checks

- `map_format.py` reports the file valid.
- Every model, box boundary and entity in the metadata appears in the map data.
- Every unmatched entity and unreadable line is in `warnings`, never dropped silently.

## Integration

**Upstream**: `edps-hierarchy-management` (metadata and index), `edps-orgmodel-update` and `edps-documentation-automation` (they edit the diagrams and domain models it reads)

**Downstream**: the Org Model Map page, which embeds the document as `<script type="application/json" id="org-model-map-data">`; `edps-model-navigation`, which builds a map page for every model level from this skill's page scripts and [level data](references/level-data-format.md)
