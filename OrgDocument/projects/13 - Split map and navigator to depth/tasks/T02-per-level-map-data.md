# T02 - Build map data for one level

**Task ID**: T02  
**Phase**: Phase 2 - Per-Level Data and Build  
**Priority**: P0-Critical  
**Estimated Effort**: 2.75 person-days (PERT; calibrated 0.8–1.6 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

edps-org-model-map builds the map data for one model level instead of the whole orgModel: the model's boundaries and entities, its sub-models as boxes, its parent, and references to classes defined at other levels.

## Objectives

- Map data per level, in a checked format

## Detailed Requirements

Covers R-006, R-016, R-017, R-027 (goals SC-001, SC-006).

- **FR-02.1**: Level data for each model and for the organization level
- **FR-02.2**: Cross-level entities carry a reference to their home level; their class data comes from the shared files
- **FR-02.3**: Map data format version raised, with the format reference and validator updated

## Acceptance Criteria

- [x] Level data for every model of a test orgModel passes the validator (and for every level of this orgModel)
- [x] An entity whose class lives in an ancestor or in the organization's master data references its home
- [ ] Building one level reads only that level's inputs and the shared class catalogue: **moved to T05**. Level data depends only on its own level (a change at a class's home changes only the home's data, tested), but it is cut from the whole map document, so a build still parses the whole orgModel; T05 skips processes whose levels are unchanged

## From the Design (T01)

- Every entity in the level's diagram is in its data, including those defined at another level, with their home (the class's home: the organization for master data).
- An entity defined elsewhere keeps only its relationships within this level.

## Result

- `edps-org-model-map/scripts/level_data.py`: `level_data(doc, folder, orgmodel)`, `levels(orgmodel)` and a command that prints one level
- Level data format 3.0 (`org-model-map-level`), [reference](../../../../.github/skills/edps-org-model-map/references/level-data-format.md), checked by `map_format.validate_level`
- `test_level_data.py`: 11 tests (cross-level entity with its home, relationships kept, far entities, classes at their home, deterministic output, a change at a home changes only the home, organization level with master data, checker, every level of this orgModel)
- run_suite.py 115 of 115

## Dependencies

- T01 (Design the per-level pages and the Model navigation folder)
