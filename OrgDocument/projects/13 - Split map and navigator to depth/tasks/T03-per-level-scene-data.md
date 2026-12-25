# T03 - Build scene data for one level

**Task ID**: T03  
**Phase**: Phase 2 - Per-Level Data and Build  
**Priority**: P0-Critical  
**Estimated Effort**: 2.17 person-days (PERT; calibrated 0.7–1.3 h)  
**Status**: Not Started  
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

- [ ] Scene data for every model of a test orgModel passes the validator
- [ ] A decomposed control points to its child level
- [ ] Building one level reads only that level's inputs and the shared settings

## Dependencies

- T01 (Design the per-level pages and the Model navigation folder)
