# Requirements Analysis Report

**Project**: PRJ-13
**Source**: [split-by-depth-description.md](../Source%20Materials/split-by-depth-description.md), [open-question-answers.md](../Source%20Materials/open-question-answers.md), [navigation-folder-decision.md](../Source%20Materials/navigation-folder-decision.md), [model-folder-links-decision.md](../Source%20Materials/model-folder-links-decision.md), [walkthrough-feedback.md](../Source%20Materials/walkthrough-feedback.md)
**Generated**: 2026-12-25T00:00:00Z
**Total Requirements**: 36

R-001 to R-014 come from the owner's description. R-015 was inferred from the current pages, which link to each other; the owner confirmed it in the T14 walkthrough (2026-12-25). R-016 to R-027 come from the owner's answers to OQ-1 to OQ-8 (2026-12-25). R-028 to R-030 come from the owner's decision to build the pages in a separate Model navigation folder, which also revised R-017 to R-019 the same day. R-031 to R-033 come from the owner's decision that each model folder links to its map and navigator. R-034 to R-036 come from the owner's walkthrough of the pages (T14).

## Requirements

| ID | Section | Text | Tags | Confidence |
|----|---------|------|------|------------|
| R-001 | Problem | Today the org model map and the process navigator are each built once, at the orgModel root level, covering every model. | assumption | high |
| R-002 | Rebuild cost | A change in a deeper sub model shall not require regenerating the maps and navigators of levels the change does not affect. | functional, nonfunctional | high |
| R-003 | Rebuild cost | Rebuilding the pages after a change shall take less time and computing than rebuilding them for the whole orgModel. | nonfunctional | medium |
| R-004 | Pages per level | An org model map shall be built in each model folder. | functional | high |
| R-005 | Pages per level | A process navigator shall be built in each model folder. | functional | high |
| R-006 | Pages per level | The map built in a model folder shall cover only the models of that level. | functional | medium |
| R-007 | Pages per level | The navigator built in a model folder shall cover only the processes of that level. | functional | medium |
| R-008 | Links between levels | Each level's map shall link to its parent level's map. | functional | high |
| R-009 | Links between levels | Each level's map shall link to its child levels' maps. | functional | high |
| R-010 | Links between levels | Each level's navigator shall link to its parent level's navigator. | functional | high |
| R-011 | Links between levels | Each level's navigator shall link to its child levels' navigators. | functional | high |
| R-012 | Links between levels | Moving between levels through these links shall feel smooth to the viewer. | nonfunctional | medium |
| R-013 | Browsing from any level | The viewer shall be able to open the map at any level and start browsing from there. | functional | high |
| R-014 | Browsing from any level | The viewer shall be able to open the navigator at any level and start browsing from there. | functional | high |
| R-015 | Map and navigator | The map and the navigator of the same level shall keep linking to each other. | functional | high |
| R-016 | Map scope | Each level's map shall show the model's own boundaries and entities in full, and each direct sub-model as a named box that links to that sub-model's map; no page shows the whole hierarchy at once. | functional | high |
| R-017 | Organization level | The pages at the root of the Model navigation folder shall show the organization level: the top processes as boxes that link down, and the organization's master data. | functional | high |
| R-018 | Organization level | The organization level's pages shall keep today's file names (org-model-map.html and process-navigator.html), and the live references to today's pages at the orgModel root shall be updated to their new place. | constraint | high |
| R-019 | Shared material | The page scripts and the organization's master data shall be kept once at the root of the Model navigation folder and loaded by each page through a relative script reference that works when the page is opened from file://. | functional, constraint | high |
| R-020 | Shared material | A page shall no longer need to be one self-contained file; it shall load nothing beyond the shared files in the orgModel. | constraint | high |
| R-021 | Step inside | Stepping inside a decomposed control in the navigator shall open the child level's navigator page. | functional | high |
| R-022 | Step inside | Going back from a child navigator page, with its Back control or the browser's back button, shall return to the parent page at the step left, carried in the page address. | functional | high |
| R-023 | Breadcrumbs | Each page shall show a breadcrumb trail with the full path from the root, each part a link to that level's page. | functional | high |
| R-024 | Rebuilding | Each page shall record a fingerprint of the inputs it was built from, and the builder shall rebuild only the pages whose inputs changed. | functional | high |
| R-025 | Rebuilding | edps-orgmodel-update shall run that builder after an orgModel change, and rebuilding named model folders by hand shall remain possible. | functional | high |
| R-026 | Rebuild cost | The improvement shall be measured on build time for large organizations, the size of the version-control change after a small model change, and the time of the assisted refresh. | nonfunctional | high |
| R-027 | Cross-level content | An entity whose class is defined at another level (an ancestor model or the organization's master data) shall appear on the map where it is used, with its properties, and link to the level that defines it; its data shall come from the shared files, so the page is not rebuilt when only the defining level changes. | functional | high |
| R-028 | Navigation folder | The maps and navigators shall be built in a folder separate from the orgModel, OrgDocument/Model navigation, so that building them never writes into the model data. | functional, constraint | high |
| R-029 | Navigation folder | The Model navigation folder shall mirror the model hierarchy: one folder per model folder, under the same numbers, holding that level's map and navigator. | functional | high |
| R-030 | Navigation folder | The organization's figure set and verb settings shall stay in the orgModel as inputs; the pages shall use them without the builder writing into the orgModel. | constraint | medium |
| R-031 | Links from model folders | Each model folder's main.md shall link to that level's map and navigator in the Model navigation folder. | functional | high |
| R-032 | Links from model folders | The link shall be written when a model folder is created, by the skills that create model folders, and once for the existing model folders; the page builders shall not write it. | functional, constraint | medium |
| R-033 | Links from model folders | The orgModel's hierarchy index (hierarchy-index.md) shall link to the organization level's map and navigator. | functional | medium |
| R-034 | Walkthrough | A level's map shall show every relationship of the entities it draws, including those declared in another diagram; a relationship to an entity at another level shall be drawn as a line to that level's ring. | functional | high |
| R-035 | Walkthrough | The entities of a box shall be laid out so that the lines between them do not run through another entity or overlap, and each line can be clicked on its own. | functional, usability | high |
| R-036 | Walkthrough | Models (the focused model, its rings, sub-model icons and placeholders) shall be drawn as rounded rectangles and entities as rectangles, so that the map uses the screen better. | functional, usability | high |

## Current State

Measured on 2026-12-25 against this orgModel, for context; not requirements:

- 14 models with a collaboration diagram, up to three levels deep (`01/05/01`); model 02 has no sequence diagram yet.
- `build_map_page.py` and `build_navigator_page.py` each take under 0.1 s for the whole orgModel.
- Each rebuild rewrites `org-model-map.html` (148 KB) and `process-navigator.html` (238 KB) at the orgModel root.
- `edps-orgmodel-update` rebuilds both pages after every orgModel change.
- Live references to the root pages: the skills `edps-org-model-map`, `edps-process-navigator` and `edps-orgmodel-update`; orgModel 03's `main.md`; the `OrgModelMapPage` entry in the organization's `domain-model.md`; test cases `tc-maint-003` (03) and `tc-map-001` (01/05/01).

## Open Questions

All answered 2026-12-25 ([answers](../Source%20Materials/open-question-answers.md)).

| ID | Refs | Question | Answered by |
|----|------|----------|-------------|
| OQ-1 | R-006, R-007 | What does "only the current level" include? A model's own collaboration, boundaries and entities for certain; are its direct sub-models shown (as named boxes or placeholders that link down), and does any page, such as the root map, still give the overview of the whole hierarchy? | R-016 |
| OQ-2 | R-004, R-005 | What is built at the orgModel root, which has no collaboration diagram of its own: an organization page listing the top processes (01, 02, 03) and the organization's master data, replacing today's two root pages under the same file names? | R-017, R-018 |
| OQ-3 | R-002, R-003 | Shared material is needed at every level: the page scripts, the figure set, the verb settings and the organization's master data. Should each page carry its own copy (each page stays one self-contained file, as the gates check today, but a change to shared material rebuilds every page), or should the pages load shared files kept in one place (smaller pages, but no longer single files)? | R-019, R-020 |
| OQ-4 | R-010, R-011, R-012 | In the navigator, stepping inside a decomposed control now plays its sub-process on the same page, and Back returns to the step left. With one page per level, should stepping inside open the child level's page and Back return to the parent page at the step left? | R-021, R-022 |
| OQ-5 | R-002 | Which pages does a change affect? The changed model's own pages always; the parent's pages when what the parent shows of the child changes (its name, a new or removed sub-model); the descendants' pages when the breadcrumb trail shows ancestors' names. Should the trail show the full path from the root (renaming a top model then rebuilds everything below) or only the parent? | R-023 |
| OQ-6 | R-002 | Who decides what to rebuild: edps-orgmodel-update working it out from what changed (which files, or which models' inputs differ from what the pages were built from), or the person naming the model folders to rebuild? | R-024, R-025 |
| OQ-7 | R-003 | The full rebuild takes under 0.1 s for this orgModel's 14 models; each rebuild rewrites a 148 KB map and a 238 KB navigator. Is the cost to cut mainly build time in larger organizations, the size of each change in version control, the time of the assisted refresh, or all of these? The answer sets how success is measured. | R-026 |
| OQ-8 | R-006 | Some map content crosses levels: an entity whose class is defined at an ancestor level, relationships between classes from different levels, and organization master data referenced from every process. How should a level's map show these: as links to the level that defines them, or repeated on every page that uses them? | R-027 |

## Glossary Suspects
- Org model map (edps-org-model-map)
- Process navigator (edps-process-navigator)
- Model folder / level
- Sub model
- Parent and child levels
- Decomposed control
- Breadcrumb trail
- Self-contained page
- Organization master data
- Figure set
