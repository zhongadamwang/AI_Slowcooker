# T10 - Tests across the skills

**Task ID**: T10  
**Phase**: Phase 5 - Verify and Release  
**Priority**: P0-Critical  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.3–0.6 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-26

## Description

Make sure the new checks and the kept sections are covered, and the suites pass without this repository's orgModel.

## Objectives

- Confidence the lifecycles stay correct

## Detailed Requirements

Covers R-013, R-018, R-019, R-020 (goals SC-002, SC-004, SC-005).

- **FR-10.1**: Unit tests per check and command; tests in the writing skills
- **FR-10.2**: Suites pass with the orgModel moved aside, and check it when present

## Acceptance Criteria

- [x] run_suite.py and gate lint pass: suite 130/130, gate lint 46/46
- [x] Tests pass without the orgModel: with `OrgDocument/orgModel` moved aside, the skill's 64 tests pass (1 skipped) and the suite passes 130/130

## Work Done (2026-12-26)

- Every check has unit tests: LC-1, LC-2 and LC-7 in test_lifecycle_format.py; LC-3 and LC-4 there and in test_check_lifecycles.py; LC-5, LC-6 and LC-8 in test_check_lifecycles.py. Every command option is tested (`--needs`, `--json`, `--report`; `--class`, `--undecided`, `--apply`).
- edps-entity-lifecycle has 64 tests: format 23, check 21, propose 15, writing skills 3, gate 2. edps-hierarchy-management's place_classes.py has 2 tests for moving lifecycles.
- New: test_check_lifecycles.py checks this repository's orgModel when there is one (no errors) and skips otherwise.
- The suite was run with the orgModel moved aside and again with it in place.

## Dependencies

- T06 (Existing skills keep lifecycles and run the check)
- T07 (Gate, catalogue and suite for the new skill)
- T09 (Write and check this organization's lifecycles)
