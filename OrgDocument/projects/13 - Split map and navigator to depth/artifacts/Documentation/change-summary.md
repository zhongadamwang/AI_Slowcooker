# Change Summary — PRJ-13 Split map and navigator to depth

**Project**: PRJ-13
**Sources**: [split-by-depth-description.md](../Source%20Materials/split-by-depth-description.md), [open-question-answers.md](../Source%20Materials/open-question-answers.md), [navigation-folder-decision.md](../Source%20Materials/navigation-folder-decision.md), [model-folder-links-decision.md](../Source%20Materials/model-folder-links-decision.md), [walkthrough-feedback.md](../Source%20Materials/walkthrough-feedback.md)
**Branch**: `split-map-navigator`, from `main` at 32eacff; pushed, not merged
**Prepared**: 2026-12-25, for the owner's sign-off in T15

## What the project built

The Org Model Map and the Process Navigator, until now one page each for the whole orgModel, are built **one model level at a time** into `OrgDocument/Model navigation/`, a folder tree that mirrors the orgModel's (`Model navigation/01/05/02/` for `orgModel/01/05/02/`):

- **Each level has its own map and navigator.** A page shows only its level: the model in full and its sub-models as boxes or icons that open their own level. The organization level's pages sit at the folder's root.
- **Every page links up, down and across.** A breadcrumb trail names every ancestor, Up goes to the parent, the map and navigator of a level link to each other, and stepping inside a control in the navigator opens the child level's page; Back returns to the step left.
- **A change rebuilds only what it touches.** The build keeps a hash of each process's inputs and rewrites a level's `level-data.js` only when its text changes; page scripts, the figure set and a model index are written once into `shared/`. Renaming a model rewrites the index and that model's data, not the pages below it.
- **The orgModel is only read.** The pages moved out of the orgModel; each model folder's `main.md`, and the hierarchy index, carry a **Browse** line linking to that model's map and navigator.
- **The map after the walkthrough.** Every relationship of an entity drawn at a level is shown, its far end drawn as the other model's ring; entities are laid out in a grid that keeps lines short, clear of other entities and clickable; models are rounded rectangles and entities rectangles.

## Skill changes

| Skill | Version | Tasks | Change |
|---|---|---|---|
| `edps-model-navigation` | new, 1.0.0 (S44) | T04–T05, T09–T13, T14, T15 | Builds the Model navigation folder: shared files and model index (format 1.0), two-tier incremental build (`build_navigation.py`, `build-state.json`), model-folder Browse links (`model_links.py --add`); gate 0.2.0 (organization-level files, every page a level page loading only the folder's own files); 41 tests including headless-browser tests |
| `edps-org-model-map` | 2.8.0 → 2.9.0 | T02, T06, T08, T13, T14 | Level data format 3.0 (`level_data.py`, `map_format.validate_level`); map page level mode; master data box at the organization level; class homes for cross-level entities; every relationship kept with far ends drawn as rings; grid layout keeping lines clear; rounded rectangles; 74 tests |
| `edps-process-navigator` | 1.0.0 → 2.0.0 | T03, T07, T11 | Level scene format 2.0 (`level_scenes.py`, `scene_format.validate_level`); navigator page level mode (`NavigatorPage.startLevel`: stepping inside opens the child page, Back returns via the address); `build_navigator_page.py --out` now required and never inside the orgModel (the breaking change behind the major version); 109 tests |
| `edps-orgmodel-update` | 1.4.0 → 1.5.1 | T09, T15 | Its refresh step runs the Model navigation build instead of rebuilding the two single pages; a project mention removed from its SKILL.md |
| `edps-hierarchy-management` | 2.2.0 → 2.3.0 | T10 | New model folders get the Browse line; the hierarchy index links the organization level's pages |
| `edps-documentation-automation` | 1.3.0 → 1.4.0 | T10 | Its `main.md` template carries the Browse line |
| `edps-project-document-management` | 2.3.0 → 2.4.0 | T10 | The same, for the folders it creates |
| `edps-workflow-orchestrator` | 2.1.0 → 2.2.0 | T04 | Catalogues `edps-model-navigation` as S44 (Visualization, run on demand) |
| `edps-migration-tools` | unchanged | T10 | Its migration test skips links into `Model navigation/` |
| Skills `INDEX.md`, `README.md` | INDEX 2.11.0 → 2.12.0 | T04, T15 | Entries for `edps-model-navigation`; map and navigator rows name the per-level formats |

## orgModel and Model navigation changes

| Path | Change | Task |
|---|---|---|
| `OrgDocument/Model navigation/` | New: 15 levels, each with `org-model-map.html`, `process-navigator.html` and `level-data.js`, plus `shared/` and `build-state.json` | T11, rebuilt in T13, T14 |
| `OrgDocument/orgModel/org-model-map.html`, `process-navigator.html` | Removed: the single pages left the orgModel | T11 |
| 14 model folders' `main.md`, `hierarchy-index.md` | A Browse line linking to the model's pages | T10 |
| `03/main.md`, `domain-model.md`, two test cases | Links to the old root pages pointed at the new folder | T11 |

No model content changed: diagrams, domain models and metadata are read as they are.

## Decisions along the way

| Decision | Where recorded |
|---|---|
| Own level plus child boxes; organization-level pages under the same names; shared files loaded by relative script reference; step inside opens the child page; full-path breadcrumbs; fingerprint-based rebuild; cost measured on build time, change size and refresh time; cross-level entities linked to their home | [open-question-answers.md](../Source%20Materials/open-question-answers.md) (OQ-1 to OQ-8) |
| Pages in a separate Model navigation folder mirroring the hierarchy, not in the orgModel | [navigation-folder-decision.md](../Source%20Materials/navigation-folder-decision.md), R-028 to R-030 |
| Each model folder links to its pages, written once by the folder-creating skills | [model-folder-links-decision.md](../Source%20Materials/model-folder-links-decision.md), R-031 to R-033 |
| A new skill for the build (D-1); the figure set copied into `shared/` (D-2); sibling rings kept (D-3) | [per-level design](../Design/per-level-design.md), T01 |
| Relationships to other levels shown after all, drawn to rings (reversing the T01 choice); layout that keeps lines clear; rounded rectangles | [walkthrough-feedback.md](../Source%20Materials/walkthrough-feedback.md), R-034 to R-036 |
| Safari's `file://` limit documented rather than worked around | [walkthrough-feedback.md](../Source%20Materials/walkthrough-feedback.md) §3, T14 |

## Requirements and goals

All 36 requirements are covered by completed tasks ([task breakdown](../Analysis/task-breakdown.md)); R-015, inferred at the start, was confirmed by the owner in T14. The seven success criteria are met:

| Goal | Evidence |
|---|---|
| SC-001 Every model and the organization level has its own map and navigator in a mirrored tree | 15 levels built (T11); gate checks every page is a level page (T12) |
| SC-002 Parent, children, ancestors and the other page reachable; model folders link to their pages | Breadcrumbs, Up and child links (T06, T07); 36 Browse links resolve (T10, T11); owner: "All links are correct" (T14) |
| SC-003 Stepping inside opens the child page; Back returns to the step left | Browser test of step inside and back (T07) |
| SC-004 Only changed pages rewritten; measured against a full rebuild | One leaf change: 2 files, about 3 KB of diff, against 0.5–19 MB for the single pages; 0.07–0.29 s against 0.10–0.99 s for 14 to 1,210 models ([rebuild cost](../Testing/rebuild-cost.md), T13) |
| SC-005 Nothing written into the orgModel; pages load only the folder's files from `file://` | Build test and gate (T05, T12) |
| SC-006 Cross-level entities drawn where used, linked to their home, not rebuilt when only the home changes | Class homes in the level data; cross-level entity card (T02, T06) |
| SC-007 The owner finds moving between levels smooth and can start at any level | "All things I tried are good"; "The revised map is working as expected" (T14) |

## Known limits

- **Safari and direct opening.** Safari lets a page opened from `file://` load files only from its own folder and below, so a level page double-clicked in Safari shows an empty map. Browsing down from the root page works, as do Chrome, Edge and Firefox, or Safari with "Disable local file restrictions". Documented in `edps-model-navigation`; the owner chose this over self-contained pages.
- **Dense levels.** A level whose entities relate to most other models (01/05: Domain Concepts and Org Model are organization master data) shows many lines to the rings; they are kept apart and each can be clicked.
- **Small windows.** At 760×640, one line on 01/01 and one on 01/05 still pass through another entity.

## Effort

| | |
|---|---|
| Estimated (PERT, T01–T15) | 27.71 person-days |
| Actual (T01–T14) | about 13 hours, within one calendar day (2026-12-25), plus the owner's reviews |
| T15 | about 30 minutes |

Per-task actuals are in [task tracking](../../tasks/task-tracking.md#progress-against-schedule).

## Verification at close

- `edps-integration-testing`'s `run_suite.py`: 123 of 123 checks.
- `run_gate.py --lint`: 45 of 45 gates clean; the `edps-model-navigation` gate passes on the built folder.
- Unit tests: `edps-org-model-map` 74, `edps-process-navigator` 109, `edps-model-navigation` 41, all passing.
- Every command in the four changed SKILL.md files run as written (T15): the map, scene and navigator builders, the format checkers, the figure checker and sheet, `build_navigation.py --refresh` (nothing to rewrite) and `model_links.py` (every folder linked).
