# T15 - Document the per-level pages and close the project

**Task ID**: T15  
**Phase**: Phase 5 - Verify and Release  
**Priority**: P0-Critical  
**Estimated Effort**: 1.67 person-days (PERT; calibrated 0.5–1.0 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

Update both skills' SKILL.md files, INDEX.md and README.md, raise versions, write the change summary and get the owner's sign-off.

## Objectives

- Close with the docs matching the scripts

## Detailed Requirements

Covers R-018, R-025, R-028 (goals SC-001, SC-002, SC-003, SC-004, SC-005, SC-006, SC-007).

- **FR-15.1**: SKILL.md quick starts run as written
- **FR-15.2**: Versions raised; INDEX and README updated
- **FR-15.3**: Change summary in artifacts/Documentation
- **FR-15.4**: Owner sign-off

## Acceptance Criteria

- [ ] Every command in the SKILL.md files runs
- [ ] run_suite.py and gate lint pass
- [ ] The owner signs off

## Dependencies

- T09 (edps-orgmodel-update runs the incremental build)
- T10 (Link each model folder to its pages)
- T13 (Measure the rebuild cost against a full rebuild)
- T14 (Walk through the per-level pages with the owner)
