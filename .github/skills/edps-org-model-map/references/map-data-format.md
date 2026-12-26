# Org Model Map — Map Data Format 2.2

**Status**: Normative for `build_map_data.py` and `map_format.py`
**Origin**: PRJ-08 T06; 2.0 from SCOPE-CHG-001 (M3 walkthrough); 2.1 from PRJ-11 T10 (dispositions and class owners); 2.2 adds where each class is defined. See [Version History](#version-history)
**Last Updated**: 2026-12-15

The map page reads one JSON document, the **map data**. The builder ([`scripts/build_map_data.py`](../scripts/build_map_data.py)) writes it from the orgModel, [`scripts/map_format.py`](../scripts/map_format.py) checks it, and the page never reads orgModel files itself. Per DD-008 the document is embedded in the single HTML file as:

```html
<script type="application/json" id="org-model-map-data">{ ... }</script>
```

The builder may also write it on its own as `org-model-map-data.json` for checks and debugging.

The page uses the words *model*, *level*, *boundary*, *entity*, *property* and *relationship*. The builder maps orgModel terms onto them, so the page does not depend on orgModel internals. The mapping:

| Page term | orgModel source | Decision |
|---|---|---|
| Model | The single *Organisation* model; a process (`root_process` in `hierarchy-metadata.json`); or a decomposed participant (node with `status: "decomposed"`) | DD-004, DD-010, schema 1.3 root convention |
| Level | The model's depth: 0 for Organisation, 1 for a process, and node `level` + 2 for a submodel | DD-005, DD-010 |
| Boundary | A `box ... end` block in a model's collaboration diagram (`box_boundaries`) | DD-001 |
| Entity | A participant node with `type: "entity"` | DD-002 |
| Property | An attribute of the entity's domain-model class | DD-003 |
| Relationship | A relationship in a class diagram that has the entity's class at one or both ends | DD-003 |
| Placeholder | A control participant whose decomposition is planned (`disposition: "planned"`), drawn where its sub-model will be | PRJ-11 R-034 |
| Owner | The participant that owns an entity's class, from the `Owner` column of the model's `domain-model.md` (`domain_classes` in schema 1.4) | PRJ-11 R-035 |

## Top Level

| Field | Type | Meaning | Source |
|---|---|---|---|
| `format` | `"org-model-map"` | Identifies the document | constant |
| `format_version` | `"2.2"` | This specification's version. Readers also accept `"2.1"` and `"2.0"` (see [Version History](#version-history)) | constant |
| `generated_at` | ISO-8601 string | When the builder ran. The only field that changes between runs on an unchanged orgModel | builder clock |
| `sources` | array of Source | Every file read, so the page can show where content came from (ENT-001 OrgModelDocument) | `orgModel/hierarchy-index.json` and the files it lists |
| `models` | array of Model | The Organisation model and every model of every process | `hierarchy-metadata.json` |
| `levels` | array of Level | Models grouped by level | derived from `models` |
| `boundaries` | array of Boundary | Every box boundary | `hierarchy-metadata.json` `box_boundaries` |
| `entities` | array of Entity | Every business entity | `hierarchy-metadata.json` nodes with `type: "entity"`, plus `domain-model.md` |
| `relationships` | array of Relationship | Class-diagram relationships that touch at least one entity's class | `domain-model.md` class diagrams |
| `placeholders` | array of Placeholder | Controls whose decomposition is planned | `hierarchy-metadata.json` control nodes with `disposition: "planned"` |
| `class_homes` | array of ClassHome | Where each business class of a process is defined (its home, by the entity placement rule), so the page can say where a related class that is not a participant lives | `hierarchy-metadata.json` `domain_classes` |
| `warnings` | array of string | Problems the builder found, for example an entity with no class | builder |

Top-level arrays (including `placeholders`) are sorted by `id` (`sources` by `path`, `levels` by `level`, `class_homes` by `process` then `class`) so that a rebuild of an unchanged orgModel gives identical output apart from `generated_at`.

## IDs

IDs are stable and come from the metadata (REC-003). They are built from a **process key**: the `root_process.id` slug, for example `skill-development-process`. Node keys are unique within one process's metadata, so:

| Object | ID pattern | Example |
|---|---|---|
| Organisation model | `organisation` (the builder warns if a process key is also `organisation`) | `organisation` |
| Process model | `<process>` | `skill-development-process` |
| Submodel | `<process>/<node key of the decomposed participant>` | `skill-development-process/Skills` |
| Entity | `<process>/<node key>` | `skill-development-process/Registry` |
| Placeholder | `<process>/<node key of the planned control>` | `skill-development-process/Validation` |
| Boundary | `<model id>#<box label>` | `skill-development-process#EDPS Skill Navigator System` |
| Relationship | `<model id>:<source class>-><target class>:<n>`, where `n` counts from 1 among relationships with the same ends in that diagram | `skill-development-process:HierarchyMetadata->ProcessNode:1` |
| Source | path relative to the repository root | `OrgDocument/orgModel/01/hierarchy-metadata.json` |

Entity, submodel and placeholder IDs share one namespace per process. This is safe because they are node keys.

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
| `name` | string | Display name | `Organisation` (builder option `--root-name`); for a process and a sub-model, its name in `hierarchy-index.json` (from the model's `main.md` heading, since folders are named by number only). A sub-model missing from the index falls back to the decomposed node's `label`, with a warning |
| `process` | string \| null | Process key; null for Organisation | `root_process.id` |
| `level` | integer | 0 for Organisation, 1 for a process, and node `level` + 2 for a submodel | node `level` |
| `parent` | string \| null | Parent model id: null for Organisation, `organisation` for a process | the model whose diagram declares the decomposed node (its `parent_id`, or the process) |
| `children` | array of model ids | Submodels, in diagram order; for Organisation, the processes in index order | decomposed nodes among the model's participants |
| `boundary` | boundary id \| null | For a submodel: the box in the parent's diagram that holds the decomposed participant, so the page can draw the submodel inside it. Null for Organisation and processes, or when the participant is outside every box | decomposed node's `box_boundary` |
| `diagram` | string \| null | Path of the model's `collaboration.md`, relative to the repository root; null for Organisation | `decomposition_link`, or `collaboration.md` for a process |
| `domain_model` | string \| null | Path of the `domain-model.md` beside `diagram`, or null if absent | file system |
| `boundaries` | array of boundary ids | The model's box boundaries, in diagram order | `box_boundaries[<diagram>]` |
| `entities` | array of entity ids | Business entities declared in this model's diagram, in diagram order, including those outside every box | entity nodes whose `source_diagram` is this model's diagram |
| `placeholders` | array of placeholder ids | Planned controls declared in this model's diagram, in diagram order | placeholders whose `model` is this model |
| `linked_models` | array of model ids | Models, other than this one, holding an entity at the other end of a relationship that starts or ends at one of this model's entities | derived from `relationships` |

**What a focused model shows (DD-011).** The page shows the focused model's parent and siblings, and for each relationship from one of its entities to another model's entity, the branch just below the two models' closest common ancestor (or the ancestor itself when the entity is in an ancestor). The data gives everything this needs: `parent`, `children` and each entity's `model`. `linked_models` lets the page find related models without walking all relationships.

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
| `owner` | string \| null | Participant alias that owns the entity's class, as written in the `Owner` column of the entity's own model's `domain-model.md`; `"Organization"` for organization master data (a class the organization's domain model, `OrgDocument/orgModel/domain-model.md`, owns); null when none is recorded | `domain_classes[<model's domain-model.md>]` |
| `placed_under` | model id \| placeholder id \| null | When the owner is a decomposed control of the same model, its submodel; when it is a planned control, its placeholder. The page draws the entity beneath that icon. Null otherwise, including an entity that owns its own class | derived from `owner` |

**Class resolution.** The class name is looked up in the entity's own model's `domain-model.md`, then in each ancestor model's, up to the process root, then in the organization's domain model (organization master data), then in the other models of the process. The first definition with attributes or methods wins, because a model that only references a class draws it by name (entity placement); when every match is name-only, the nearest one is used. When no class is found, `class` is null, the entity is listed in `warnings`, and the page shows it with its name and boundary but no properties (T05 decision; recorded in PRJ-08's `artifacts/Analysis/entity-class-mismatch.md`).

**Ownership.** The owner is looked up only in the entity's own model, by its class (or by its participant id when it has no class). An owner that is the entity itself, a leaf control, or a participant not in the diagram leaves `placed_under` null.

## ClassHome

| Field | Type | Meaning | Source |
|---|---|---|---|
| `class` | string | Class name | entities table row |
| `process` | string | Process key | process |
| `model` | model id | The model whose `domain-model.md` entities table defines the class; the highest one if several still do. `organisation` for organization master data, listed under every process | `domain_classes` key; the organization's domain model |

The page uses it on a related-class chip: a class with a home is described as defined there but not a participant; a class without one as not on the map yet. An entity whose `owner` is `"Organization"` is shown as organization master data.

## Placeholder

| Field | Type | Meaning | Source |
|---|---|---|---|
| `id` | string | See IDs | process + node key |
| `model` | model id | Model whose diagram declares the control | node `source_diagram` |
| `boundary` | boundary id \| null | Containing box; null when outside every box | node `box_boundary` |
| `name` | string | Display name | node `label` |
| `participant` | string | Participant alias in the diagram | node key (last segment) |
| `rationale` | string \| null | Why it is planned, as recorded in the `%% Disposition:` comment | node `disposition_rationale` |

A decomposed control is a submodel, not a placeholder. Controls marked `leaf-by-decision` or `out-of-scope`, and controls with no disposition, are not on the map.

## Property

| Field | Type | Meaning | Source |
|---|---|---|---|
| `name` | string | Attribute name | `+name: Type` in the class body |
| `type` | string \| null | Attribute type as written; null when not given | same |
| `visibility` | `"public"` \| `"private"` \| `"protected"` \| `"package"` | From the `+`, `-`, `#` or `~` marker (public when absent) | same |
| `description` | string \| null | Always null so far, because class diagrams carry no descriptions. Kept for ENT-006 | — |

## Relationship

| Field | Type | Meaning | Source |
|---|---|---|---|
| `id` | string | See IDs | builder |
| `model` | model id | Model whose class diagram states the relationship | `domain-model.md` location; `organisation` for one the organization's domain model states, which holds in every process that has the classes |
| `kind` | `"association"` \| `"dependency"` \| `"inheritance"` \| `"realization"` \| `"composition"` \| `"aggregation"` \| `"link"` | Mermaid arrow: `-->`, `..>`, `--\|>`, `..\|>`, `*--`, `o--`, `--` or `..` (reversed forms such as `<\|--` are normalised so that `source` is the specialised, whole or pointing end) | relationship line |
| `label` | string \| null | Text after `:` | relationship line |
| `source_class`, `target_class` | string | Class names at each end, after normalisation | relationship line |
| `source_cardinality`, `target_cardinality` | string \| null | Quoted multiplicities, for example `"1"` or `"*"` | relationship line |
| `source_entity`, `target_entity` | entity id \| null | The entity whose `class` is that class in the same process; null when no entity has it | `entities[].class` |
| `cross_boundary` | boolean | True when both entities are present and their `boundary` values differ, including one boxed and one not | derived |
| `cross_model` | boolean | True when both entities are present and belong to different models | derived |

A relationship is included only when at least one end has an entity. The relationship view draws a line between two entities when both `source_entity` and `target_entity` are set. A relationship with only one entity end is drawn as a dashed *ghost class chip* named after the other class, just outside the entity's boundary (PRJ-08 T08 decision). Selecting a line with `cross_boundary: true` highlights exactly the two boundaries of its entities (R-015). A line with `cross_boundary: false` highlights none.

If an entity relates to itself, it gives `source_entity == target_entity`, which is never cross-boundary.

Several entities with the same class in one process can occur, for example in two submodels. In that case the relationship is repeated once per pair of entity ends. Each copy keeps the same relationship id with an `@<n>` suffix, and a warning is added. A relationship of the organization's domain model holds in every process, so it is repeated once per process: each copy's id ends with `@<process key>` (and `.<n>` when it is repeated within that process too), so that an id never depends on which other processes a build read.

## Example

The Organisation model with one process, which has one submodel. It shows:
- a cross-boundary relationship (`Order` → `Invoice`);
- a cross-model relationship (`Order` → `PriceRule`, which also links the root and the submodel);
- a relationship with a single entity end (`Order` → `Customer`);
- an entity with no class (`AuditLog`).

```json
{
  "format": "org-model-map",
  "format_version": "2.2",
  "generated_at": "2026-12-10T12:00:00Z",
  "sources": [
    {"path": "OrgDocument/orgModel/01/01/domain-model.md", "kind": "domain-model", "process": "order-process", "last_updated": null},
    {"path": "OrgDocument/orgModel/01/domain-model.md", "kind": "domain-model", "process": "order-process", "last_updated": null},
    {"path": "OrgDocument/orgModel/01/hierarchy-metadata.json", "kind": "hierarchy-metadata", "process": "order-process", "last_updated": "2026-12-10T09:00:00Z"},
    {"path": "OrgDocument/orgModel/hierarchy-index.json", "kind": "index", "process": null, "last_updated": null}
  ],
  "models": [
    {
      "id": "order-process",
      "name": "Order Process",
      "process": "order-process",
      "level": 1,
      "parent": "organisation",
      "children": ["order-process/Orders"],
      "boundary": null,
      "diagram": "OrgDocument/orgModel/01/collaboration.md",
      "domain_model": "OrgDocument/orgModel/01/domain-model.md",
      "boundaries": ["order-process#Online Store", "order-process#Back Office"],
      "entities": ["order-process/AuditLog", "order-process/Invoice", "order-process/OrderStore"],
      "placeholders": [],
      "linked_models": ["order-process/Orders"]
    },
    {
      "id": "order-process/Orders",
      "name": "Order Handling Boundary",
      "process": "order-process",
      "level": 2,
      "parent": "order-process",
      "children": [],
      "boundary": "order-process#Online Store",
      "diagram": "OrgDocument/orgModel/01/01/collaboration.md",
      "domain_model": "OrgDocument/orgModel/01/01/domain-model.md",
      "boundaries": ["order-process/Orders#Pricing"],
      "entities": ["order-process/Rules"],
      "placeholders": [],
      "linked_models": ["order-process"]
    },
    {
      "id": "organisation",
      "name": "Organisation",
      "process": null,
      "level": 0,
      "parent": null,
      "children": ["order-process"],
      "boundary": null,
      "diagram": null,
      "domain_model": null,
      "boundaries": [],
      "entities": [],
      "placeholders": [],
      "linked_models": []
    }
  ],
  "levels": [
    {"level": 0, "models": ["organisation"]},
    {"level": 1, "models": ["order-process"]},
    {"level": 2, "models": ["order-process/Orders"]}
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
     "participant": "AuditLog", "class": null, "class_source": null, "properties": [], "operations": [],
     "owner": null, "placed_under": null},
    {"id": "order-process/Invoice", "model": "order-process", "boundary": "order-process#Back Office", "name": "Invoice",
     "participant": "Invoice", "class": "Invoice", "class_source": "OrgDocument/orgModel/01/domain-model.md",
     "properties": [
       {"name": "invoice_id", "type": "String", "visibility": "public", "description": null},
       {"name": "amount", "type": "Decimal", "visibility": "public", "description": null}
     ], "operations": ["issue()"],
     "owner": null, "placed_under": null},
    {"id": "order-process/OrderStore", "model": "order-process", "boundary": "order-process#Online Store", "name": "Order Store",
     "participant": "OrderStore", "class": "Order", "class_source": "OrgDocument/orgModel/01/domain-model.md",
     "properties": [
       {"name": "order_id", "type": "String", "visibility": "public", "description": null},
       {"name": "status", "type": "OrderStatus", "visibility": "public", "description": null},
       {"name": "internal_notes", "type": "String", "visibility": "private", "description": null}
     ], "operations": ["place()", "cancel()"],
     "owner": null, "placed_under": null},
    {"id": "order-process/Rules", "model": "order-process/Orders", "boundary": "order-process/Orders#Pricing", "name": "Price Rules",
     "participant": "Rules", "class": "PriceRule", "class_source": "OrgDocument/orgModel/01/01/domain-model.md",
     "properties": [
       {"name": "rule_id", "type": "String", "visibility": "public", "description": null},
       {"name": "discount", "type": "Decimal", "visibility": "public", "description": null}
     ], "operations": [],
     "owner": null, "placed_under": null}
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
  "placeholders": [],
  "class_homes": [
    {"class": "Invoice", "process": "order-process", "model": "order-process"},
    {"class": "Order", "process": "order-process", "model": "order-process"},
    {"class": "PriceRule", "process": "order-process", "model": "order-process/Orders"}
  ],
  "warnings": [
    "order-process/AuditLog: no domain-model class named 'AuditLog' in its process"
  ]
}
```

In this example, selecting the `Order -> Invoice` line highlights **Online Store** and **Back Office** (R-015). Focusing `Order Process` shows the Organisation ring as its parent, and the `Order -> PriceRule` line points to the `Order Handling` submodel drawn inside it.

## Coverage of the Org Model Content Domain

| Domain entity (domain-concepts.md) | Represented by |
|---|---|
| ENT-001 OrgModelDocument | `sources` (path, kind, last_updated) |
| ENT-002 Model | `models` (id, name, level, parent, children) |
| ENT-003 ModelLevel | `levels` (Level 0 is the Organisation model) |
| ENT-004 Boundary | `boundaries` (id, label, model, entities) |
| ENT-005 Entity | `entities` (id, name, boundary, properties). The stereotype is always `entity` (DD-002), so it is not repeated |
| ENT-006 Property | `entities[].properties` (name, type, description) |
| ENT-007 Relationship | `relationships` (id, source_entity, target_entity, label) |

## Scope Limits

- One process's classes do not resolve another process's entities. Class names are only unique within a process.
- Participants other than business entities (actor, boundary and control) are not listed. Boundaries keep their `participant_count` so the page can say how full a box is.
- Exploration state (selection, zoom) belongs to the page and is not part of the data (ENT-012).

## What Real Data Gives Today

Built from the orgModel as of 2026-12-11: the Organisation model and 3 process models (Level 1) with no submodels, 8 boundaries, 12 entities (2 with a class: `Report` → `Assessment`, `MetadataStore` → `HierarchyMetadata`), and 8 relationships, all single-ended, so the map shows ghost chips but no entity-to-entity lines yet. Lines appear as classes are added for the ten unmatched entities, or entity participants for the related classes.

## Version History

| Version | Date | Change | Reading an older file |
|---|---|---|---|
| 2.2 | 2026-12-23 | Added `class_homes`. Class resolution prefers a definition with members, anywhere in the process | Compatible: a 2.1 or 2.0 file is read as having no class homes |
| 2.1 | 2026-12-15 | Added `placeholders` (planned controls), `Model.placeholders`, and `Entity.owner` and `Entity.placed_under` (PRJ-11 T10, R-034, R-035) | Compatible: a 2.0 file is read as having no placeholders and no owners. `map_format.py` and the page accept both |
| 2.0 | 2026-12-11 | Organisation model added at Level 0; processes move to Level 1 and submodels to node `level` + 2. `Model.process` and `Model.diagram` may be null (Organisation only). `Model.entities` is in diagram order. (SCOPE-CHG-001, DD-010) | Not compatible: rebuild. No page read 1.0 |
| 1.0 | 2026-12-10 | First version (PRJ-08 T06), with `Model.boundary` added in T08 | — |
