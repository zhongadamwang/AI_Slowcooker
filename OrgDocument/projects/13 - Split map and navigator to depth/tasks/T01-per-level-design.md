# T01 - Design the per-level pages and the Model navigation folder

**Task ID**: T01  
**Phase**: Phase 1 - Design  
**Priority**: P0-Critical  
**Estimated Effort**: 2.17 person-days (PERT; calibrated 0.7–1.3 h)  
**Status**: Complete (approved by the owner 2026-12-25)  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

Decide the details the answers leave open, and show them to the owner as a design note with a mock of one level's map and navigator.

## Objectives

- Agree one design before the builders change

## Detailed Requirements

Covers R-016, R-017, R-019, R-020, R-021, R-022, R-023, R-024, R-027, R-028, R-029, R-030 (goals SC-001, SC-003, SC-005, SC-006).

- **FR-01.1**: Folder layout of Model navigation: page names in each folder, where the shared files sit, and how pages reach the figure set and settings in the orgModel without the builder writing there
- **FR-01.2**: What a level's map data and scene data hold: the model, its child boxes, cross-level entities with their home, links up and down
- **FR-01.3**: Shared files: which scripts and data, their names, and how a page loads them from file://
- **FR-01.4**: Page addresses: opening a level, returning to a step after stepping inside, the map's selected entity
- **FR-01.5**: Fingerprint: which inputs a page depends on and where the fingerprint is recorded
- **FR-01.6**: Which skill owns the build command that builds both pages for every level

## Acceptance Criteria

- [x] A design note in artifacts/Design covers each item above ([per-level-design.md](../artifacts/Design/per-level-design.md))
- [x] A mock of one level's map and navigator opens from file:// and links to a mock parent and child (every level, generated from today's pages; 13 of 13 Chrome checks)
- [x] The owner approves the design (2026-12-25; decisions D-1 to D-3)

## Dependencies

- None
