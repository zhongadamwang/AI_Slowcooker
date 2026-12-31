# T12 - Fixtures and tests across the skills

**Task ID**: T12  
**Phase**: Phase 5 - Verify and Release  
**Priority**: P0-Critical  
**Estimated Effort**: 1.62 person-days (PERT; calibrated 0.2–0.7 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-30  
**Last Updated**: 2026-12-30

## Description

Add alignment fixtures for rules and citations, and make sure the suites pass, also without this repository's orgModel.

## Objectives

- Confidence the rules stay correct

## Detailed Requirements

Covers R-012, R-016, R-024 (goals SC-003, SC-005).

- **FR-12.1**: Positive and negative fixtures: a valid rules model, a rule with no source, an unresolved target, a missing cited rule
- **FR-12.2**: Suites pass with the orgModel moved aside
- **FR-12.3**: The other models' shapes unchanged apart from optional citations

## Acceptance Criteria

- [ ] run_fixtures.py, run_suite.py and gate lint pass
- [ ] Tests pass without the orgModel

## Dependencies

- T06 (Cite rules from use-case scripts and API errors)
- T07 (Let lifecycle transitions cite rules)
- T08 (Make source references trace-only and state the context rule)
- T10 (Migrate the orgModel's rules)
- T11 (Gate, catalogue and integration)
