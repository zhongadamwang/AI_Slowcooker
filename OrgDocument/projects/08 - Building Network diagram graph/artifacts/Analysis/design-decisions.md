# Design Decisions — Org Model Map

**Project**: PRJ-08  
**Last Updated**: 2026-12-12

Decisions made during domain analysis (DD-001 to DD-005) at kickoff in T01 (DD-006 to DD-009), and at the M3 mockup walkthrough (DD-010, DD-011, see [SCOPE-CHG-001](../Changes/2026-12-11-SCOPE-CHG-001-map-levels-and-focus-view.md)), when testing with the eService Express sample models (DD-012), after PRJ-09's folder renaming (DD-013), and in T13 (DD-014), each tied to the conflict or open question it settles. Every decision is reflected in [domain-concepts.md](domain-concepts.md) and [domain-alignment.md](domain-alignment.md).

## Decisions

| ID | Decision | Settles | Affects | Date |
|----|----------|---------|---------|------|
| DD-001 | A map **Boundary** is a box boundary in a model's collaboration diagram (a Mermaid `box ... end` block). Boundary-stereotype participants and `[NN]-[Name]Boundary` folders are not map boundaries; boundary folders appear as submodels. | CONF-001 | R-003, R-011, R-015 | 2026-12-10 |
| DD-002 | A map **Entity** is a business entity: a collaboration participant with the `entity` stereotype. Actor, boundary and control participants are not shown as entities. | CONF-002 | R-005, R-013, R-014 | 2026-12-10 |
| DD-003 | A business entity's **properties** are the attributes of the domain-model class with the same name, and its **relationship lines** are that class's class-diagram relationships (not collaboration messages). Entity names must match class names. | CONF-002 | R-006, R-012, R-013, R-014 | 2026-12-10 |
| DD-004 | The **model tree** comes from `hierarchy-metadata.json`. Model information the map needs but the file lacks is added to the file, and the skills that write it (chiefly `hierarchy-management`) are updated as needed. | CONF-004, OQ-1 (tree part) | R-001, R-002, R-004, R-020 | 2026-12-10 |
| DD-005 | **Model levels** are derived from each node's `level` value in `hierarchy-metadata.json`; no separate level record is kept. | CONF-003 | R-002, R-010 | 2026-12-10 |
| DD-006 | **Related models** of a selected model are its parent, its direct children, and every model linked to it, meaning a relationship line (DD-003) joins one of its business entities to an entity in the selected model, even across branches of the tree. All other models shrink into one shared bubble per level. T06 defines the exact link test in the map data format. | OQ-3 | R-010 | 2026-12-10 |
| DD-007 | **Selection is shared**: one selection drives both the hierarchy view and the relationship view. Selecting a model in either view focuses it in both. | OQ-4 | R-008 | 2026-12-10 |
| DD-008 | **Delivery**: the map is a single self-contained HTML file with the map data embedded. It opens straight from disk (`file://`) with no server or CI. To pick up orgModel changes, first refresh `hierarchy-metadata.json` (gap G-03), then re-run the build command, which rewrites the HTML file. This also settles REC-005. | OQ-2, REC-005 | R-020, R-021 | 2026-12-10 |
| DD-009 | **Quality checks**: R-017 (game-like), R-018 (easy to operate), R-019 (not technically heavy) and R-021 (easy to update) are judged by the project owner's sign-off. R-017–R-019 are reviewed at M3 on the mockup and again at M6 on the finished page. R-021 is reviewed at M6, after the owner has run the documented update steps once. Each requirement is recorded as pass or fail, with notes, in the T15 validation report. No numeric targets are set. Walkthrough tasks, click limits and a one-command update target were offered and not adopted. | OQ-5 | R-017, R-018, R-019, R-021 | 2026-12-10 |
| DD-010 | **One Organisation model at Level 0.** The map has a single root model, *Organisation*, that holds every orgModel process as a submodel. Processes are at Level 1, and a decomposed participant is at its node `level` + 2. The Organisation model has no diagram, boundaries or entities of its own. Supersedes the level numbering of DD-005 (levels are still derived from `level`, with no separate record). | M3 feedback I-1 | R-002, R-010 | 2026-12-11 |
| DD-011 | **What a focused model shows.** Around the focused model: its parent (always), its siblings (always), and, for each relationship from one of its entities to an entity in another branch, the branch just below the two models' closest common ancestor (an entity in an ancestor model itself shows that ancestor). An entity in a descendant points to the child submodel drawn inside the focused model. Every shown model is a named ring; no other model appears, so there is no shared "+N" bubble. Between one entity and one target there is one line, whose card lists every relationship it stands for. Supersedes DD-006's shared bubble and its related-model set. | M3 feedback I-2, R-019 | R-009, R-010, R-012, R-019 | 2026-12-11 |
| DD-012 | **Lines join business entities only.** A relationship line is drawn only when both of its classes belong to business entities on the map. A relationship to an actor, boundary or control class, including a control that is decomposed and shown as a submodel, is not drawn as a line. A decomposed control is a box boundary (its submodel), not an entity. Confirms DD-002 for lines. | Test with the eService Express sample models | R-005, R-006 | 2026-12-11 |
| DD-013 | **Model names come from the hierarchy index.** Since PRJ-09, model folders are named by number only, and each model's name is its `main.md` heading. The map takes every process and sub-model name from `OrgDocument/orgModel/hierarchy-index.json`, which now lists each sub-model's number path, level and name (index version 1.1, written by `hierarchy-management`). A sub-model missing from the index falls back to its participant label, with a warning. | Owner's request on 2026-12-12: sub-models showed their participant label (for example *Recipe Package Workflow*) instead of the model's own name (*RecipeWorkflow Boundary*) | `org-model-map` `build_map_data.py` and map data format; `hierarchy-management` `build_metadata.py` (index 1.1) | 2026-12-12 |
| DD-014 | **Names in words.** Where the page shows a class name that is not a business entity's name (ghost chips, relationship text in cards) or a property type, it is split into words (`PackageReview` → *Package Review*, `SCMControlSystem` → *SCM Control System*, `ProcessNode[]` → *list of Process Node*), and underscores in relationship labels become spaces (`conducted_by` → *conducted by*). Entity and model names are shown as written. | R-019 (T13): raw class names were technical detail in the default views | `org-model-map` `map-scene.js` (`words`, `typeWords`, card text) | 2026-12-12 |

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
