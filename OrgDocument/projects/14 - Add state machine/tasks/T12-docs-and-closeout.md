# T12 - Document the lifecycles and close the project

**Task ID**: T12  
**Phase**: Phase 5 - Verify and Release  
**Priority**: P0-Critical  
**Estimated Effort**: 1.12 person-days (PERT; calibrated 0.3–0.7 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

Update the SKILL.md files, INDEX.md and README.md, raise versions, write the change summary and get the owner's sign-off.

## Objectives

- Close with the docs matching the scripts

## Detailed Requirements

Covers R-003, R-020 (goals SC-001, SC-002, SC-003, SC-004, SC-005, SC-006).

- **FR-12.1**: SKILL.md quick starts run as written
- **FR-12.2**: Versions raised; INDEX and README updated
- **FR-12.3**: Change summary in artifacts/Documentation
- **FR-12.4**: Owner sign-off

## Acceptance Criteria

- [ ] Every command in the SKILL.md files runs
- [ ] run_suite.py and gate lint pass
- [ ] The owner signs off

## Dependencies

- T07 (Gate, catalogue and suite for the new skill)
- T10 (Tests across the skills)
- T11 (Review the lifecycles with the owner)
