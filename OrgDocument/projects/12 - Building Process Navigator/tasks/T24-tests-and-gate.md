# T24 - Test the navigator and complete its gate

**Task ID**: T24  
**Phase**: Phase 4 - Verify and Release  
**Priority**: P0-Critical  
**Estimated Effort**: 2.25 person-days (PERT 1.5/2/4, confidence 84%)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-24  
**Last Updated**: 2026-12-24

## Description

Bring the tests together: data, roles and items, page behaviour, and the gate, so the navigator is checked like the other skills and its tests run without this repository's orgModel.

## Objectives

- The navigator is verified by the suite

## Detailed Requirements

Covers R-016, R-018, R-019, R-020 (goals SC-001, SC-002, SC-004).

- **FR-24.1**: Fixture-based tests; repository tests skip when the orgModel is absent
- **FR-24.2**: Page tests skip when no headless browser is installed
- **FR-24.3**: Gate checks the built page and the data

## Acceptance Criteria

- [ ] `run_suite.py` passes, including the navigator's tests
- [ ] The navigator's tests pass with OrgDocument/orgModel moved away

## Dependencies

- T19 (Step through a scene)
- T20 (Animate a scene)
- T21 (Move between levels and processes)
- T22 (Open a model's flow, domain model and sub-processes)
- T23 (Link the navigator and the org model map both ways)
