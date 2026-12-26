# Org Model Map — Level Data Format 3.0

**Status**: Normative for `scripts/level_data.py` and `map_format.validate_level`
**Last Updated**: 2026-12-25

The map can be built one model level at a time: one page per model folder, each drawing only that level. A level's page reads its **level data**, cut from the whole map data ([map data format 2.2](map-data-format.md)) by [`scripts/level_data.py`](../scripts/level_data.py). Names of other models are not in it: the page takes them from the model index built beside the pages. A level's data therefore changes only when that level's own model changes.

A **level** is a model folder relative to the orgModel (`"01"`, `"01/05"`), or `""` for the organization level.

## Top Level

| Field | Type | Meaning |
|---|---|---|
| `format` | `"org-model-map-level"` | Identifies the document |
| `format_version` | `"3.0"` | This specification's version |
| `folder` | string | The level's folder; `""` for the organization |
| `model` | Model | The level's model, as in map data 2.2, with the changes below |
| `boundaries` | array of Boundary | The model's boxes, in diagram order (2.2 Boundary) |
| `entities` | array of Entity | Every entity the level's diagram uses, in diagram order |
| `far_entities` | array of FarEntity | Entities at another level that a relationship here ends at, sorted by `id` |
| `relationships` | array of Relationship | Relationships with at least one end drawn here (2.2 Relationship), sorted by `id` |
| `placeholders` | array of Placeholder | The model's planned controls (2.2 Placeholder), sorted by `id` |
| `classes` | array of Class | Classes whose home is this level, with their members, sorted by `class` |
| `class_homes` | array of ClassHome | Where the classes of this level's single-ended relationships are defined (2.2 ClassHome), so a ghost chip can name its home; sorted by class |
| `warnings` | array of string | The whole build's warnings that concern this level |

There is no timestamp: building an unchanged level gives identical text, which lets a build compare a level's inputs with what it last wrote.

## Model

The 2.2 Model, except:

- `entities` lists every entity in `entities`, including those declared in another diagram.
- `linked_models` lists the **folders** of the levels holding a far entity.
- `child_boundaries` (object) gives, for each child model id, the box of this level it sits in, or null when it is outside every box; the page draws the sub-model's icon there.
- For the organization level, `boundaries` holds one box, `organisation#Organization master data`, and `children` the processes.

## Entity

The 2.2 Entity, with every entity's `model` set to the level's model (it is drawn here), plus:

| Field | Type | Meaning |
|---|---|---|
| `home` | string \| null | The folder of the level that defines the entity's class; `null` when that is this level. `""` for organization master data |

When `home` is not null, `properties` and `operations` are empty: the page loads them from the home level's `classes`.

**Entities declared elsewhere.** An entity node belongs to the diagram that declares it first. When a level's diagram uses an entity declared in another diagram of the process, the level still draws it, in the box the diagram puts it in, with `placed_under` null. Like the level's own entities, it keeps every relationship: an end at another level is a far entity, so the context around the level shows as lines to the rings.

**Organization level.** Each organization master-data class (a class the organization's domain model gives to the `Organization`) is one entity, `organisation/<Class>`, in the master-data box, with its members and `home` null.

## FarEntity

| Field | Type | Meaning |
|---|---|---|
| `id` | string | The entity id |
| `model` | model id | The model that declares it |
| `name` | string | Display name |
| `class` | string \| null | Its class |

The page draws a relationship to a far entity as a line to that level's ring.

## Relationship

The 2.2 Relationship. `cross_model` is true when one end is a far entity; `cross_boundary` is true when the ends are in different boxes or one end is far.

## Class

| Field | Type | Meaning |
|---|---|---|
| `class` | string | Class name |
| `properties` | array of Property | Its attributes (2.2 Property) |
| `operations` | array of string | Its methods as written |

Listed at the class's home: the model whose `domain-model.md` entities table defines it, or the organization level for master data.

## Checks (`validate_level`)

- Every top-level field is present with the right type; `format` and `format_version` match.
- `model.boundaries` and `model.entities` list `boundaries` and `entities` in order; every boundary and entity belongs to the level's model; a box's entities are in that box.
- An entity with a `home` carries no members; `home` is never the level's own folder.
- Every relationship has an end drawn here, and every end is an entity or a far entity.
- `far_entities`, `relationships`, `placeholders` and `classes` are sorted and do not repeat.
- `model.child_boundaries` names every child, and each box it names is a box of this level.

## Building

```bash
python3 .github/skills/edps-org-model-map/scripts/level_data.py 01/05     # print one level's data
python3 .github/skills/edps-org-model-map/scripts/level_data.py ""        # the organization level
```

`level_data.levels(orgmodel_dir)` returns every level's data at once, for a build that writes the pages.
