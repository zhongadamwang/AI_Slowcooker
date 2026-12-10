# Design Decisions — Org Model Map

**Project**: PRJ-08  
**Last Updated**: 2026-12-10

Decisions made during domain analysis, each tied to the conflict or open question it settles. Every decision is reflected in [domain-concepts.md](domain-concepts.md) and [domain-alignment.md](domain-alignment.md).

## Decisions

| ID | Decision | Settles | Affects | Date |
|----|----------|---------|---------|------|
| DD-001 | A map **Boundary** is a box boundary in a model's collaboration diagram (a Mermaid `box ... end` block). Boundary-stereotype participants and `[NN]-[Name]Boundary` folders are not map boundaries; boundary folders appear as submodels. | CONF-001 | R-003, R-011, R-015 | 2026-12-10 |
| DD-002 | A map **Entity** is a business entity: a collaboration participant with the `entity` stereotype. Actor, boundary and control participants are not shown as entities. | CONF-002 | R-005, R-013, R-014 | 2026-12-10 |
| DD-003 | A business entity's **properties** are the attributes of the domain-model class with the same name, and its **relationship lines** are that class's class-diagram relationships (not collaboration messages). Entity names must match class names. | CONF-002 | R-006, R-012, R-013, R-014 | 2026-12-10 |
| DD-004 | The **model tree** comes from `hierarchy-metadata.json`. Model information the map needs but the file lacks is added to the file, and the skills that write it (chiefly `hierarchy-management`) are updated as needed. | CONF-004, OQ-1 (tree part) | R-001, R-002, R-004, R-020 | 2026-12-10 |
| DD-005 | **Model levels** are derived from each node's `level` value in `hierarchy-metadata.json`; no separate level record is kept. | CONF-003 | R-002, R-010 | 2026-12-10 |

## Data Sources (resulting from DD-001 to DD-005)

| Map content | Source |
|---|---|
| Model tree, levels, submodels | `orgModel/[NN] - [Process]/hierarchy-metadata.json` |
| Boundaries and the business entities inside them | `hierarchy-metadata.json` once G-01 is added; today only `collaboration.md` box blocks |
| Entity properties and relationship lines | `domain-model.md` class diagram of the model that contains the entity |

## hierarchy-metadata.json Gap Analysis (for DD-004)

Compared against schema 1.2 in `.claude/skills/hierarchy-management/references/hierarchy-metadata-schema.md`. The file's `nodes` already record every participant of each decomposed diagram with its `type` (actor, boundary, control, entity), `level`, `parent_id`, `children`, `folder` and `source_diagram`, so decomposed controls give the model tree and `type: entity` nodes give the business entities. These are the gaps:

| ID | Missing information | Why the map needs it | Proposed addition | Priority |
|----|---------------------|----------------------|-------------------|----------|
| G-01 | Which box boundary each participant sits in | Boundaries contain entities (DD-001); cross-boundary links highlight both boxes (R-015) | Per node: `box_boundary` (box label, or null when outside any box). Optionally a per-diagram `box_boundaries` list | High |
| G-02 | No orgModel process has a `hierarchy-metadata.json` yet, and the file is only written when a participant is decomposed | Without it the map has no tree for any process | A `hierarchy-management` operation that builds or refreshes the file from an existing process folder, including undecomposed processes (root participants only) | High |
| G-03 | Changes to `collaboration.md` made outside decomposition or rollback (for example adding an entity participant) do not update the file | The page must stay in step with the orgModel (R-020) | The same build/refresh operation, run after any orgModel edit; `orgmodel-update` and `documentation-automation` call it after they change a collaboration diagram | High |
| G-04 | The root process is not a node: `root_process` holds its id, name and folder, while level-0 participants have `parent_id: null` | The tree needs a single top model per process | Either add the root as a node, or document that `root_process` is the top model and `parent_id: null` means "child of the root" | Medium |
| G-05 | No index across orgModel processes; each process root has its own file | The map shows all Org models, not one process | An orgModel-level index listing each process's `hierarchy-metadata.json`, or the map scans `orgModel/*/hierarchy-metadata.json` | Medium |
| G-06 | No link from an entity node to its domain-model class | DD-003 relies on name matching | Optional per entity node: `domain_class` (class name when it differs from the participant id) | Low |
| G-07 | `hierarchy_statistics.boundary_count` counts boundary-stereotype participants, not box boundaries | Avoid confusing it with map boundaries (DD-001) | Leave as is; document the difference, and add `box_boundary_count` if G-01 is adopted | Low |

### Skills likely to need updates

| Skill | Change |
|---|---|
| `hierarchy-management` | Schema 1.3 with G-01 (and G-04, G-06); build/refresh operation for G-02 and G-03 |
| `hierarchy-validation` | Check `box_boundary` values against the box blocks in each `collaboration.md` |
| `orgmodel-update`, `documentation-automation` | Call the refresh operation after changing a collaboration diagram (G-03) |
| `change-impact-analysis`, `edps-compliance` | Confirm they tolerate the new optional fields (they read the file) |

These changes are proposals to be planned as project tasks; none has been made yet.
