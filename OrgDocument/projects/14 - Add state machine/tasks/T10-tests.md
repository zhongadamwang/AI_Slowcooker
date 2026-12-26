# T10 - Tests across the skills

**Task ID**: T10  
**Phase**: Phase 5 - Verify and Release  
**Priority**: P0-Critical  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.3–0.6 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

Make sure the new checks and the kept sections are covered, and the suites pass without this repository's orgModel.

## Objectives

- Confidence the lifecycles stay correct

## Detailed Requirements

Covers R-013, R-018, R-019, R-020 (goals SC-002, SC-004, SC-005).

- **FR-10.1**: Unit tests per check and command; tests in the writing skills
- **FR-10.2**: Suites pass with the orgModel moved aside, and check it when present

## Acceptance Criteria

- [ ] run_suite.py and gate lint pass
- [ ] Tests pass without the orgModel

## Dependencies

- T06 (Existing skills keep lifecycles and run the check)
- T07 (Gate, catalogue and suite for the new skill)
- T09 (Write and check this organization's lifecycles)
