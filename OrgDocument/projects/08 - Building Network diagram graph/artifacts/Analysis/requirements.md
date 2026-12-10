# Requirements Analysis Report

**Project**: PRJ-08
**Source**: [org-model-map-requirements.md](../Source%20Materials/org-model-map-requirements.md)
**Generated**: 2026-12-10T00:00:00Z
**Total Requirements**: 21

## Requirements

| ID | Section | Text | Tags | Confidence |
|----|---------|------|------|------------|
| R-001 | Core Synopsis | The Org Model Map shall present the Org model document's hierarchy and collaboration diagrams as an interactive, navigable visual map. | functional | high |
| R-002 | The Map's Core Structure | The Org Model Map shall provide a hierarchy view: a model tree that presents the models in levels. | functional | high |
| R-003 | The Map's Core Structure | The relationship view shall show the boundaries of each model level. | functional | high |
| R-004 | The Map's Core Structure | The relationship view shall show the submodels of each model level. | functional | high |
| R-005 | The Map's Core Structure | The relationship view shall show the entities of each model level. | functional | high |
| R-006 | The Map's Core Structure | The relationship view shall show the relationships between entities of each model level. | functional | high |
| R-007 | Core Synopsis | The hierarchy tree shall be displayed alongside the relationship view. | functional | medium |
| R-008 | The Map's Core Structure | The hierarchy view and the relationship view shall provide complementary ways to navigate the same model landscape. | functional | medium |
| R-009 | Progressive Exploration | Selecting a model shall enlarge that model's bubble. | functional | high |
| R-010 | Progressive Exploration | When a model is selected, its related models shall shrink into a shared level. | functional | medium |
| R-011 | Progressive Exploration | Boundaries shall remain visible while a model is selected, to preserve context. | functional, nonfunctional | high |
| R-012 | Progressive Exploration | Relationship lines shall remain visible while a model is selected, to preserve context. | functional, nonfunctional | high |
| R-013 | Progressive Exploration | Selecting an entity shall reveal that entity's properties. | functional | high |
| R-014 | Progressive Exploration | A link between entities in different boundaries shall be selectable. | functional | high |
| R-015 | Progressive Exploration | Selecting a cross-boundary link shall highlight the boundaries that contain both linked entities. | functional | high |
| R-016 | Progressive Exploration | The user shall be able to continue exploring by selecting another model. | functional | high |
| R-017 | Design Constraint: Engaging, Not Technically Heavy | The map's interaction shall feel active and game-like. | nonfunctional | medium |
| R-018 | Design Constraint: Engaging, Not Technically Heavy | The map shall remain easy to operate. | nonfunctional | medium |
| R-019 | Design Constraint: Engaging, Not Technically Heavy | The map shall make model structure and relationships clearer without exposing unnecessary technical complexity. | nonfunctional | medium |
| R-020 | Maintenance Requirement | The Org Model Map shall be delivered as a web page. | constraint | medium |
| R-021 | Maintenance Requirement | The web page shall be straightforward to update when the Org model document changes. | nonfunctional | medium |

## Glossary Suspects
- Org model
- Org model document
- Org Model Map
- model
- submodel
- model level
- boundary
- entity
- property
- relationship
- cross-boundary link
- hierarchy view
- relationship view
- collaboration diagram
- bubble

## Open Questions

| ID | Related | Question | Status | Answer |
|----|---------|----------|--------|--------|
| OQ-1 | R-001, R-020 | What format is the Org model document in (e.g. this repository's orgModel Markdown files with Mermaid diagrams, or something else)? The source says it is not defined. | answered | 2026-12-10 (DD-004): the model tree comes from each orgModel process's hierarchy-metadata.json; boundaries and business entities from collaboration.md, properties and relationships from domain-model.md (see design-decisions.md). |
| OQ-2 | R-020 | How should changes to the Org model document reach the web page: manual regeneration, an automated build step, or reading the document live? The source says it is not defined. | partly answered | 2026-12-10 (DD-004): hierarchy-metadata.json is kept current by hierarchy-management (gap G-03 adds a refresh after orgModel edits); how the page picks up a refreshed file is still open. |
| OQ-3 | R-010 | Which models count as "related" to a selected model (parent, children, siblings, linked models), and what does "shrink into a shared level" look like? | open | — |
| OQ-4 | R-008 | Should selecting a model in one view also select it in the other view? | open | — |
| OQ-5 | R-017, R-018, R-019, R-020 | How will "game-like", "easy to operate", "not technically heavy" and "straightforward to update" be judged? No measurable target is given. | open | — |
