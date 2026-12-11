# Org Model Map — Map Data Format 1.0

**Project**: PRJ-08
**Task**: T06
**Status**: Draft for M3 review
**Last Updated**: 2026-12-10 (Model `boundary` added during T08)

> This is format **1.0**, the T06 design record. Since T07 the maintained specification is [`.github/skills/org-model-map/references/map-data-format.md`](../../../../../.github/skills/org-model-map/references/map-data-format.md). It is now format 2.0, which adds the Organisation model at Level 0 ([SCOPE-CHG-001](../Changes/2026-12-11-SCOPE-CHG-001-map-levels-and-focus-view.md)).

The map page reads one JSON document, the **map data**. The builder (T07) writes it from the orgModel, and the page never reads orgModel files itself. Per DD-008 the document is embedded in the single HTML file as:

```html
<script type="application/json" id="org-model-map-data">{ ... }</script>
```

The builder may also write it on its own as `org-model-map-data.json` for checks and debugging.

The page uses the words *model*, *level*, *boundary*, *entity*, *property* and *relationship*. The builder maps orgModel terms onto them, so the page does not depend on orgModel internals. The mapping:

| Page term | orgModel source | Decision |
|---|---|---|
| Model | A process (`root_process` in `hierarchy-metadata.json`) or a decomposed participant (node with `status: "decomposed"`) | DD-004, schema 1.3 root convention |
| Level | The model's depth: 0 for a process, and node `level` + 1 for a submodel | DD-005 |
| Boundary | A `box ... end` block in a model's collaboration diagram (`box_boundaries`) | DD-001 |
| Entity | A participant node with `type: "entity"` | DD-002 |
| Property | An attribute of the entity's domain-model class | DD-003 |
| Relationship | A relationship in a class diagram that has the entity's class at one or both ends | DD-003 |

## Top Level

| Field | Type | Meaning | Source |
|---|---|---|---|
| `format` | `"org-model-map"` | Identifies the document | constant |
| `format_version` | `"1.0"` | This specification's version | constant |
| `generated_at` | ISO-8601 string | When the builder ran. The only field that changes between runs on an unchanged orgModel | builder clock |
| `sources` | array of Source | Every file read, so the page can show where content came from (ENT-001 OrgModelDocument) | `orgModel/hierarchy-index.json` and the files it lists |
| `models` | array of Model | Every model of every process | `hierarchy-metadata.json` |
| `levels` | array of Level | Models grouped by level | derived from `models` |
| `boundaries` | array of Boundary | Every box boundary | `hierarchy-metadata.json` `box_boundaries` |
| `entities` | array of Entity | Every business entity | `hierarchy-metadata.json` nodes with `type: "entity"`, plus `domain-model.md` |
| `relationships` | array of Relationship | Class-diagram relationships that touch at least one entity's class | `domain-model.md` class diagrams |
| `warnings` | array of string | Problems the builder found, for example an entity with no class | builder |

Top-level arrays are sorted by `id` (`sources` by `path`, `levels` by `level`) so that a rebuild of an unchanged orgModel gives identical output apart from `generated_at`.

## IDs

IDs are stable and come from the metadata (REC-003). They are built from a **process key**: the `root_process.id` slug, for example `skill-development-process`. Node keys are unique within one process's metadata, so:

| Object | ID pattern | Example |
|---|---|---|
| Process (root) model | `<process>` | `skill-development-process` |
| Submodel | `<process>/<node key of the decomposed participant>` | `skill-development-process/Skills` |
| Entity | `<process>/<node key>` | `skill-development-process/Registry` |
| Boundary | `<model id>#<box label>` | `skill-development-process#EDPS Skill Navigator System` |
| Relationship | `<model id>:<source class>-><target class>:<n>`, where `n` counts from 1 among relationships with the same ends in that diagram | `skill-development-process:HierarchyMetadata->ProcessNode:1` |
| Source | path relative to the repository root | `OrgDocument/orgModel/01 - Skill Development Process/hierarchy-metadata.json` |

Entity and submodel IDs share one namespace per process. This is safe because they are node keys.

## Source

| Field | Type | Meaning | Source |
|---|---|---|---|
| `path` | string | File path relative to the repository root | the file read |
| `kind` | `"index"` \| `"hierarchy-metadata"` \| `"domain-model"` | What the file is | builder |
| `process` | string \| null | The process key it belongs to; null for the index | `root_process.id` |
| `last_updated` | string \| null | `last_updated` of a metadata file, or null | `hierarchy-metadata.json` |

## Model

| Field | Type | Meaning | Source |
|---|---|---|---|
| `id` | string | See IDs | `root_process.id` + node key |
| `name` | string | Display name | `root_process.name`, or the decomposed node's `label` |
| `process` | string | Process key | `root_process.id` |
| `level` | integer | 0 for a process, and node `level` + 1 for a submodel | node `level` |
| `parent` | string \| null | Parent model id; null for a process | the model whose diagram declares the decomposed node (its `parent_id`, or the root) |
| `children` | array of model ids | Submodels, in diagram order | decomposed nodes among the model's participants |
| `boundary` | boundary id \| null | For a submodel: the box in the parent's diagram that holds the decomposed participant, so the page can draw the submodel inside it. Null for a process, or when the participant is outside every box | decomposed node's `box_boundary` |
| `diagram` | string | Path of the model's `collaboration.md`, relative to the repository root | `decomposition_link`, or `collaboration.md` for the root |
| `domain_model` | string \| null | Path of the `domain-model.md` beside `diagram`, or null if absent | file system |
| `boundaries` | array of boundary ids | The model's box boundaries, in diagram order | `box_boundaries[<diagram>]` |
| `entities` | array of entity ids | Business entities declared in this model's diagram, in diagram order, including those outside every box | entity nodes whose `source_diagram` is this model's diagram |
| `linked_models` | array of model ids | Models, other than this one, holding an entity at the other end of a relationship that starts or ends at one of this model's entities | derived from `relationships` |

**Related models (DD-006).** When a model M is selected, the related models are `parent` ∪ `children` ∪ `linked_models` of M. All other models shrink into one shared bubble per level. `linked_models` is precomputed, so the page needs no relationship walk.

## Level

| Field | Type | Meaning | Source |
|---|---|---|---|
| `level` | integer | Level number | `Model.level` |
| `models` | array of model ids | Models at this level, across all processes | derived |

## Boundary

| Field | Type | Meaning | Source |
|---|---|---|---|
| `id` | string | See IDs | model id + box `label` |
| `model` | model id | Model whose diagram has the box | `box_boundaries` key |
| `label` | string | Box label as written | `box_boundaries[].label` |
| `color` | string \| null | Mermaid colour as written, a hint for the page's palette | `box_boundaries[].color` |
| `entities` | array of entity ids | Business entities in the box | `box_boundaries[].participants` filtered to entity nodes |
| `participant_count` | integer | All participants in the box, including boundary and control participants, which are not drawn as entities | `box_boundaries[].participants` |

## Entity

| Field | Type | Meaning | Source |
|---|---|---|---|
| `id` | string | See IDs | process + node key |
| `model` | model id | Model whose diagram declares the participant | node `source_diagram` |
| `boundary` | boundary id \| null | Containing box; null when outside every box | node `box_boundary` |
| `name` | string | Display name | node `label` |
| `participant` | string | Participant alias in the diagram | node key (last segment) |
| `class` | string \| null | Domain-model class supplying properties and relationships; null when no class matches | node `domain_class`, else the node key, when that class exists |
| `class_source` | string \| null | Path of the `domain-model.md` where `class` was found | file system |
| `properties` | array of Property | The class's attributes, in class order; empty when `class` is null | class attributes in `domain-model.md` |
| `operations` | array of string | The class's methods as written, for example `conduct()` (optional display) | class methods in `domain-model.md` |

**Class resolution.** The class name is looked up first in the entity's own model's `domain-model.md`, then in each ancestor model's, up to the process root. The first match wins. When no class is found, `class` is null, the entity is listed in `warnings`, and the page shows it with its name and boundary but no properties (T05 decision; see [entity-class-mismatch.md](../Analysis/entity-class-mismatch.md)).

## Property

| Field | Type | Meaning | Source |
|---|---|---|---|
| `name` | string | Attribute name | `+name: Type` in the class body |
| `type` | string \| null | Attribute type as written; null when not given | same |
| `visibility` | `"public"` \| `"private"` \| `"protected"` \| `"package"` | From the `+`, `-`, `#` or `~` marker (public when absent) | same |
| `description` | string \| null | Always null in 1.0, because class diagrams carry no descriptions. Kept for ENT-006 | — |

## Relationship

| Field | Type | Meaning | Source |
|---|---|---|---|
| `id` | string | See IDs | builder |
| `model` | model id | Model whose class diagram states the relationship | `domain-model.md` location |
| `kind` | `"association"` \| `"dependency"` \| `"inheritance"` \| `"realization"` \| `"composition"` \| `"aggregation"` \| `"link"` | Mermaid arrow: `-->`, `..>`, `--\|>`, `..\|>`, `*--`, `o--`, `--` or `..` (reversed forms such as `<\|--` are normalised so that `source` is the specialised, whole or pointing end) | relationship line |
| `label` | string \| null | Text after `:` | relationship line |
| `source_class`, `target_class` | string | Class names at each end, after normalisation | relationship line |
| `source_cardinality`, `target_cardinality` | string \| null | Quoted multiplicities, for example `"1"` or `"*"` | relationship line |
| `source_entity`, `target_entity` | entity id \| null | The entity whose `class` is that class in the same process; null when no entity has it | `entities[].class` |
| `cross_boundary` | boolean | True when both entities are present and their `boundary` values differ, including one boxed and one not | derived |
| `cross_model` | boolean | True when both entities are present and belong to different models | derived |

A relationship is included only when at least one end has an entity. The relationship view draws a line between two entities when both `source_entity` and `target_entity` are set. Whether a relationship with only one entity end is shown, for example as a stub pointing to a class name, is a T08 design decision; the data keeps it so that T08 can choose. Selecting a line with `cross_boundary: true` highlights exactly the two boundaries of its entities (R-015). A line with `cross_boundary: false` highlights none.

If an entity relates to itself, it gives `source_entity == target_entity`, which is never cross-boundary.

Several entities with the same class in one process can occur, for example in two submodels. In that case the relationship is repeated once per pair of entity ends. Each copy keeps the same relationship id with an `@<n>` suffix, and a warning is added.

## Example

A process with one submodel. It shows:
- a cross-boundary relationship (`Order` → `Invoice`);
- a cross-model relationship (`Order` → `PriceRule`, which also links the root and the submodel);
- a relationship with a single entity end (`Order` → `Customer`);
- an entity with no class (`AuditLog`).

```json
{
  "format": "org-model-map",
  "format_version": "1.0",
  "generated_at": "2026-12-10T12:00:00Z",
  "sources": [
    {"path": "OrgDocument/orgModel/01 - Order Process/01-OrderHandlingBoundary/domain-model.md", "kind": "domain-model", "process": "order-process", "last_updated": null},
    {"path": "OrgDocument/orgModel/01 - Order Process/domain-model.md", "kind": "domain-model", "process": "order-process", "last_updated": null},
    {"path": "OrgDocument/orgModel/01 - Order Process/hierarchy-metadata.json", "kind": "hierarchy-metadata", "process": "order-process", "last_updated": "2026-12-10T09:00:00Z"},
    {"path": "OrgDocument/orgModel/hierarchy-index.json", "kind": "index", "process": null, "last_updated": null}
  ],
  "models": [
    {
      "id": "order-process",
      "name": "Order Process",
      "process": "order-process",
      "level": 0,
      "parent": null,
      "children": ["order-process/Orders"],
      "boundary": null,
      "diagram": "OrgDocument/orgModel/01 - Order Process/collaboration.md",
      "domain_model": "OrgDocument/orgModel/01 - Order Process/domain-model.md",
      "boundaries": ["order-process#Online Store", "order-process#Back Office"],
      "entities": ["order-process/AuditLog", "order-process/Invoice", "order-process/OrderStore"],
      "linked_models": ["order-process/Orders"]
    },
    {
      "id": "order-process/Orders",
      "name": "Order Handling",
      "process": "order-process",
      "level": 1,
      "parent": "order-process",
      "children": [],
      "boundary": "order-process#Online Store",
      "diagram": "OrgDocument/orgModel/01 - Order Process/01-OrderHandlingBoundary/collaboration.md",
      "domain_model": "OrgDocument/orgModel/01 - Order Process/01-OrderHandlingBoundary/domain-model.md",
      "boundaries": ["order-process/Orders#Pricing"],
      "entities": ["order-process/Rules"],
      "linked_models": ["order-process"]
    }
  ],
  "levels": [
    {"level": 0, "models": ["order-process"]},
    {"level": 1, "models": ["order-process/Orders"]}
  ],
  "boundaries": [
    {"id": "order-process#Back Office", "model": "order-process", "label": "Back Office", "color": null,
     "entities": ["order-process/AuditLog", "order-process/Invoice"], "participant_count": 3},
    {"id": "order-process#Online Store", "model": "order-process", "label": "Online Store", "color": "rgb(235, 245, 255)",
     "entities": ["order-process/OrderStore"], "participant_count": 3},
    {"id": "order-process/Orders#Pricing", "model": "order-process/Orders", "label": "Pricing", "color": null,
     "entities": ["order-process/Rules"], "participant_count": 2}
  ],
  "entities": [
    {"id": "order-process/AuditLog", "model": "order-process", "boundary": "order-process#Back Office", "name": "Audit Log",
     "participant": "AuditLog", "class": null, "class_source": null, "properties": [], "operations": []},
    {"id": "order-process/Invoice", "model": "order-process", "boundary": "order-process#Back Office", "name": "Invoice",
     "participant": "Invoice", "class": "Invoice", "class_source": "OrgDocument/orgModel/01 - Order Process/domain-model.md",
     "properties": [
       {"name": "invoice_id", "type": "String", "visibility": "public", "description": null},
       {"name": "amount", "type": "Decimal", "visibility": "public", "description": null}
     ], "operations": ["issue()"]},
    {"id": "order-process/OrderStore", "model": "order-process", "boundary": "order-process#Online Store", "name": "Order Store",
     "participant": "OrderStore", "class": "Order", "class_source": "OrgDocument/orgModel/01 - Order Process/domain-model.md",
     "properties": [
       {"name": "order_id", "type": "String", "visibility": "public", "description": null},
       {"name": "status", "type": "OrderStatus", "visibility": "public", "description": null},
       {"name": "internal_notes", "type": "String", "visibility": "private", "description": null}
     ], "operations": ["place()", "cancel()"]},
    {"id": "order-process/Rules", "model": "order-process/Orders", "boundary": "order-process/Orders#Pricing", "name": "Price Rules",
     "participant": "Rules", "class": "PriceRule", "class_source": "OrgDocument/orgModel/01 - Order Process/01-OrderHandlingBoundary/domain-model.md",
     "properties": [
       {"name": "rule_id", "type": "String", "visibility": "public", "description": null},
       {"name": "discount", "type": "Decimal", "visibility": "public", "description": null}
     ], "operations": []}
  ],
  "relationships": [
    {"id": "order-process:Order->Customer:1", "model": "order-process", "kind": "association", "label": "placed_by",
     "source_class": "Order", "target_class": "Customer", "source_cardinality": "*", "target_cardinality": "1",
     "source_entity": "order-process/OrderStore", "target_entity": null, "cross_boundary": false, "cross_model": false},
    {"id": "order-process:Order->Invoice:1", "model": "order-process", "kind": "composition", "label": "billed_by",
     "source_class": "Order", "target_class": "Invoice", "source_cardinality": "1", "target_cardinality": "1..*",
     "source_entity": "order-process/OrderStore", "target_entity": "order-process/Invoice", "cross_boundary": true, "cross_model": false},
    {"id": "order-process:Order->PriceRule:1", "model": "order-process", "kind": "dependency", "label": "priced_by",
     "source_class": "Order", "target_class": "PriceRule", "source_cardinality": null, "target_cardinality": null,
     "source_entity": "order-process/OrderStore", "target_entity": "order-process/Rules", "cross_boundary": true, "cross_model": true}
  ],
  "warnings": [
    "order-process/AuditLog: no domain-model class named 'AuditLog' in its model or any ancestor model"
  ]
}
```

In this example, selecting the `Order -> Invoice` line highlights **Online Store** and **Back Office** (R-015). Selecting the `Order Process` model keeps `Order Handling` full size twice over: it is both a child and a linked model.

## Coverage of the Org Model Content Domain

| Domain entity (domain-concepts.md) | Represented by |
|---|---|
| ENT-001 OrgModelDocument | `sources` (path, kind, last_updated) |
| ENT-002 Model | `models` (id, name, level, parent, children) |
| ENT-003 ModelLevel | `levels` |
| ENT-004 Boundary | `boundaries` (id, label, model, entities) |
| ENT-005 Entity | `entities` (id, name, boundary, properties). The stereotype is always `entity` (DD-002), so it is not repeated |
| ENT-006 Property | `entities[].properties` (name, type, description) |
| ENT-007 Relationship | `relationships` (id, source_entity, target_entity, label) |

## Scope Limits

- One process's classes do not resolve another process's entities. Class names are only unique within a process.
- Participants other than business entities (actor, boundary and control) are not listed. Boundaries keep their `participant_count` so the page can say how full a box is.
- Exploration state (selection, zoom) belongs to the page and is not part of the data (ENT-012).

## What Real Data Gives Today

Built from the orgModel as of 2026-12-10, the map has the following. Figures are from T05's metadata and mismatch report.
- Three process models and no submodels.
- 8 boundaries and 12 entities, all in process 01.
- Two entities with a class: `Report` → `Assessment` and `MetadataStore` → `HierarchyMetadata`.

None of the classes those two relate to (`Skill`, `Mentor`, `ChangeManagementProcess`, `ProcessNode`, the skill classes) is the class of another entity. So the real map has **no entity-to-entity lines yet**; it has only relationships with a single entity end. Lines appear as classes are added for the ten unmatched entities, or when entity participants are added for the related classes. T08 should decide how single-ended relationships look, so the relationship view is not empty in the meantime.
