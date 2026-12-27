# T10 - Tests across the skills

**Task ID**: T10  
**Phase**: Phase 5 - Verify and Release  
**Priority**: P0-Critical  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.3–0.5 h)  
**Status**: Complete  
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

- [x] run_suite.py and gate lint pass: 134/134, 47/47
- [x] Tests pass without the orgModel: with `OrgDocument/orgModel` moved aside, edps-api-generatemodel's tests, edps-model-validatealignment's 73 tests, all 10 fixtures and the suite pass
- [x] git shows no orgModel change: `git diff main -- OrgDocument/orgModel` is empty

## Work Done (2026-12-26)

- Coverage: the shape check, rendering and command (api_model.py); findings A1 to A9 with their edge cases (test_api_alignment.py, 19 tests); five API fixtures; the gate on the worked example and on broken models.
- New: a test that the worked example's api-model.json is valid and its api-model.md is exactly what `--render` writes (17 tests in edps-api-generatemodel).

## Dependencies

- T08 (Alignment fixtures for the API model)
- T09 (Gate, catalogue and integration)
