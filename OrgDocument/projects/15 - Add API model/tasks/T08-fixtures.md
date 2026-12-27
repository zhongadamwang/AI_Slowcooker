# T08 - Alignment fixtures for the API model

**Task ID**: T08  
**Phase**: Phase 4 - Worked Example and Integration  
**Priority**: P0-Critical  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.3–0.5 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-26  
**Last Updated**: 2026-12-26

## Description

Add positive and negative alignment fixtures for the API model and run them with run_fixtures.py.

## Objectives

- The checks proved on real files

## Detailed Requirements

Covers R-008, R-009, R-018, R-020 (goals SC-003, SC-005).

- **FR-08.1**: A valid API-only boundary (PASS)
- **FR-08.2**: An operation with an unresolved use case or entity
- **FR-08.3**: A message with no operation and an operation with no message
- **FR-08.4**: A needed API model missing

## Acceptance Criteria

- [x] run_fixtures.py passes every fixture with the expected status and findings: all 10 fixtures (5 earlier, 5 new)

## Work Done (2026-12-26)

- Five fixtures in edps-model-validatealignment, copies of the worked example with one change each: `api-only-boundary` (PASS), `api-mixed-boundary` (a direct Dispatcher with a UI entry; PASS; shows R-005 as the owner chose in D-3), `api-missing-model` (A1), `api-unmatched-message` (A8, A9), `api-bad-reference` (A6, A7); each with `scenario.md` and `expected-report.json`.
- The fixture count test now expects 10; the alignment SKILL.md and the contract's Section 8 list the new fixtures.

## Dependencies

- T05 (Match operations to collaboration messages)
- T06 (Report a missing API model)
- T07 (Add an API-only boundary to the worked example)
