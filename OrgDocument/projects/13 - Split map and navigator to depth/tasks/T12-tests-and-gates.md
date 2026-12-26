# T12 - Tests and gates for the per-level pages

**Task ID**: T12  
**Phase**: Phase 5 - Verify and Release  
**Priority**: P0-Critical  
**Estimated Effort**: 2.25 person-days (PERT; calibrated 0.7–1.3 h)  
**Status**: Complete  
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

- [x] Both skills' tests and gates pass (and edps-model-navigation's, gate S44 on this project)
- [x] run_suite.py passes (123 of 123; 45 of 45 gates lint clean)
- [x] Tests pass with no orgModel present (model-navigation, org-model-map, process-navigator, hierarchy-management, migration-tools from a copy of the skills)

## Result

- Most tests were written with each task: level data (T02, T03), shared files (T04), the build (T05), the map and navigator level pages in a browser and over the DevTools protocol (T06, T07), master data (T08), model-folder links (T10)
- Gate S44 0.2.0: the organization level's files exist; every map and navigator page in Model navigation is a level page loading its scripts from `shared/` and its data from beside it, with nothing from the network or outside the folder (R-020); checked to fail on a page that loads a network script
- Build test: every script every page loads exists inside the folder
- The navigator and map gates (S43, S42) still check a project's single-page artifacts, which those skills still build; they are unchanged
- edps-model-navigation's tests: 40 (one over the DevTools protocol, which needs Node.js; browser tests skip without a browser)

## Dependencies

- T05 (Build only the pages whose inputs changed)
- T06 (Map page for one level)
- T07 (Navigator page for one level)
- T08 (Organization-level pages at the root)
