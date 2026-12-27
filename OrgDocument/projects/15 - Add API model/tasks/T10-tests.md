# T10 - Tests across the skills

**Task ID**: T10  
**Phase**: Phase 5 - Verify and Release  
**Priority**: P0-Critical  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.3–0.5 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-26  
**Last Updated**: 2026-12-26

## Description

Make sure the new skill, the checks and the fixtures are covered, the suites pass without this repository's orgModel, and the orgModel is unchanged.

## Objectives

- Confidence the API model stays correct

## Detailed Requirements

Covers R-012, R-013, R-020 (goals SC-005).

- **FR-10.1**: Unit tests per check and command
- **FR-10.2**: Suites pass with the orgModel moved aside
- **FR-10.3**: No change under OrgDocument/orgModel

## Acceptance Criteria

- [ ] run_suite.py and gate lint pass
- [ ] Tests pass without the orgModel
- [ ] git shows no orgModel change

## Dependencies

- T08 (Alignment fixtures for the API model)
- T09 (Gate, catalogue and integration)
