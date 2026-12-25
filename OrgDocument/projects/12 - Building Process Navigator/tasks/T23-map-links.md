# T23 - Link the navigator and the org model map both ways

**Task ID**: T23  
**Phase**: Phase 3 - The Page  
**Priority**: P1-High  
**Estimated Effort**: 1.67 person-days (PERT 1/1.5/3, confidence 76%)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-24  
**Last Updated**: 2026-12-24

## Description

The map gains a link to a model's scene in the navigator, and opens on a model given in its address; the navigator links each scene to the same model on the map. The map stays the structural overview.

## Objectives

- Users move between overview and story for the same model

## Detailed Requirements

Covers R-014, R-017 (goals SC-005).

- **FR-23.1**: Map: open on a model from the page address (it has no deep link today), and a 'play in the navigator' action
- **FR-23.2**: Navigator: 'show on the map' for the current scene
- **FR-23.3**: Both pages built into the same folder, so relative links work

## Acceptance Criteria

- [x] From the map, a model opens the navigator on that model's scene
- [x] From the navigator, a scene opens the map on that model
- [x] The map's existing tests still pass

## Dependencies

- T21 (Move between levels and processes)

## Completion Notes (2026-12-24)

**Actual effort**: about 45 minutes (estimate 1.67 person-days).

- **Shared name for a model**: its folder relative to the orgModel (`01`, `01/03`). The navigator already names its scenes so; the map derives it from each model's diagram path (`modelFolders`, `modelForFolder` in `map-scene.js`), so the map data format is unchanged.
- `edps-org-model-map` 2.8.0: opens on `org-model-map.html#model=<folder>` and keeps the address in step with the focused model; a focused model shows **▶ Play in the navigator** (`process-navigator.html#scene=<folder>`) when the navigator page is beside the map at build time (`--navigator HREF`, `--no-navigator`). 3 new tests; all 53 map tests pass.
- `edps-process-navigator` 0.13.0: opens on `process-navigator.html#scene=<folder>`, keeps the address in step, and shows **Show on the map** (`org-model-map.html#model=<folder>`) when the map is beside it at build time (`--map HREF`, `--no-map`). 1 new test.
- Both pages built into `OrgDocument/orgModel/` (the default). In headless Chrome: the map opened on `#model=01/03` focused Domain Analysis and linked to `process-navigator.html#scene=01/03`; the navigator opened on `#scene=01/05/02` with its breadcrumb and linked to `org-model-map.html#model=01/05/02`; the Organisation overview, which has no scene, hides the link.
- Each page links to the other only if the other's file exists when it is built, so after a first navigator build the map is rebuilt (documented in both SKILL.md files).
- `run_suite.py`: 113 of 113.

