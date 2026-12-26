# T03 - Build scene data for one level

**Task ID**: T03  
**Phase**: Phase 2 - Per-Level Data and Build  
**Priority**: P0-Critical  
**Estimated Effort**: 2.17 person-days (PERT; calibrated 0.7–1.3 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

edps-process-navigator builds the scene data for one level: the model's own scene, its documents, and for each decomposed control the child level it opens.

## Objectives

- Scene data per level, in a checked format

## Detailed Requirements

Covers R-007, R-017, R-021 (goals SC-001, SC-003).

- **FR-03.1**: Scene data for each model and for the organization level
- **FR-03.2**: A decomposed control names the child level's page instead of carrying the child scene
- **FR-03.3**: Scene data format version raised, with the format reference and validator updated

## Acceptance Criteria

- [x] Scene data for every model of a test orgModel passes the validator (and for every level of this orgModel)
- [x] A decomposed control points to its child level
- [ ] Building one level reads only that level's inputs and the shared settings: **moved to T05**, as for T02. Each level's data depends only on its own model (a change to a child changes only the child's data, tested), but it is cut from the whole scene document

## Result

- `edps-process-navigator/scripts/level_scenes.py`: `level_scene(doc, folder)`, `levels(orgmodel)` and a command that prints one level
- Level scene format 2.0 (`process-navigator-level`), [reference](../../../../.github/skills/edps-process-navigator/references/level-scene-format.md), checked by `scene_format.validate_level`, which gives the scene every check of format 1.3 except links to other levels (a `level` flag on `validate`)
- `shared` lists only the master-data classes the level's scene uses, so a master-data change rewrites only the levels that use it; verbs stay a build-time input
- Items never cross levels: a scene's items are its own messages, so the carried-item risk did not arise
- `test_level_scenes.py`: 9 tests; run_suite.py 116 of 116

## Dependencies

- T01 (Design the per-level pages and the Model navigation folder)
