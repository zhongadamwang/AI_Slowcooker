# T09 - Build Page Shell and Hierarchy View

**Task ID**: T09  
**Phase**: Phase 3 - Map Web Page  
**Priority**: P0  
**Estimated Effort**: 2.25 person-days (PERT 1.5/2/4, confidence 84%)  
**Status**: Completed  
**Started**: 2026-12-11  
**Completed**: 2026-12-11  
**Actual Effort**: under 1 day  
**Assigned**: Unassigned  
**Category**: development  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-11

## Description

Create the web page in the delivery form chosen in T01, load the map data file, and build the hierarchy view: a model tree grouped by level, displayed beside the relationship view area, where selecting a model updates the shared selection.

## Detailed Requirements

- **Requirements**: R-002, R-007, R-008, R-021 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-006 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] Opening the page shows the model tree with every model from the data file under its level — *Done when: Checked against the data file*
- [x] The tree and the relationship view area are visible side by side on a desktop screen — *Done when: Visual check*
- [x] Selecting a model in the tree updates the selection used by the relationship view (per T01's OQ-4 answer) — *Done when: Manual or automated UI test*

## Deliverables

- Web page with hierarchy view

## Dependencies

- T07 - Build the Map Data Builder
- T08 - Design the Map Interaction and Look

## Risks

- Large trees become hard to read — *Mitigation: Collapse levels by default beyond the first two*

## Outcome

- **Page shell**: the single-file page from T10 (DD-008), built by `build_map_page.py`; it reads the embedded map data. Tree rows come from `treeRows` in [`map-scene.js`](../../../../.github/skills/edps-org-model-map/assets/map-scene.js); the tree and selection are in [`map-page.js`](../../../../.github/skills/edps-org-model-map/assets/map-page.js).
- **Criterion 1**: the tree opens fully expanded with every model: Organisation (L0) at the top, each model indented under its parent to its level, with a level badge and its number of entities. Checked by `TreeTest` on the sample data and the fixture (every model once, depth equal to level, parents before children, collapsing hides exactly the descendants), and in the browser: 8 rows for the sample's 8 models and 4 for the real orgModel's 4.
- **Criterion 2**: in the browser the tree (280 px) sits left of the relationship view (702 px) in the same row, on an 800 px wide window.
- **Criterion 3**: one selection is shared (DD-007). Browser test: clicking *Pricing* in the tree sets the selection, switches the view to Level 3 and marks Pricing's bubble; clicking the *Finance* bubble highlights Finance in the tree; on the real page, clicking *Skill Development Process* marks its bubble at Level 1. Selecting a model expands its ancestors in the tree. No console errors.
- **Left for T11**: the selected model is marked, not yet focused (enlarged, with rings for related models).
- **Tests**: `test_map_page.py` now has 9 tests (2 new tree tests).
