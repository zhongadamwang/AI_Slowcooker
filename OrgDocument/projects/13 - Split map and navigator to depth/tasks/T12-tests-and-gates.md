# T12 - Tests and gates for the per-level pages

**Task ID**: T12  
**Phase**: Phase 5 - Verify and Release  
**Priority**: P0-Critical  
**Estimated Effort**: 2.25 person-days (PERT; calibrated 0.7–1.3 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

Unit and browser tests for the per-level data, the build and the cross-page navigation; both skills' gates check per-level pages that load only the shared files.

## Objectives

- The new behaviour is checked automatically

## Detailed Requirements

Covers R-012, R-019, R-020, R-024, R-028 (goals SC-001, SC-002, SC-003, SC-004, SC-005).

- **FR-12.1**: Browser tests: open any level, move up and down, step inside and back to the step
- **FR-12.2**: Build tests: fingerprints, only changed pages rewritten, nothing written in the orgModel
- **FR-12.3**: Gates no longer require self-contained pages; they check pages load only the shared files
- **FR-12.4**: run_suite.py passes

## Acceptance Criteria

- [ ] Both skills' tests and gates pass
- [ ] run_suite.py passes
- [ ] Tests pass with no orgModel present

## Dependencies

- T05 (Build only the pages whose inputs changed)
- T06 (Map page for one level)
- T07 (Navigator page for one level)
- T08 (Organization-level pages at the root)
