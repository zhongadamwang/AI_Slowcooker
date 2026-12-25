# T09 - edps-orgmodel-update runs the incremental build

**Task ID**: T09  
**Phase**: Phase 4 - Integration  
**Priority**: P1-High  
**Estimated Effort**: 0.54 person-days (PERT; calibrated 0.2–0.3 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

edps-orgmodel-update's refresh step runs the one build command instead of rebuilding both root pages, and reports the pages it rewrote.

## Objectives

- The update workflow rebuilds only what changed

## Detailed Requirements

Covers R-002, R-025 (goals SC-004).

- **FR-09.1**: Refresh step runs the build command
- **FR-09.2**: Rebuilding named folders by hand documented
- **FR-09.3**: Version raised

## Acceptance Criteria

- [x] The refresh step names one command and no root pages
- [x] The skill's checks pass (run_suite.py 122 of 122)

## Result

- `edps-orgmodel-update` 1.5.0: its metadata refresh step runs `edps-model-navigation`'s `build_navigation.py --refresh` (which does the same refresh first), lists the files it wrote in `orgmodel-update-summary.md`, and names `--folder` for rebuilding a level by hand
- The figure-set check stays, now noting that the next build copies the set to every page
- One sentence keeps the single-page rebuild for an organization that still keeps those pages
- No other skill instructs rebuilding the root pages; the map and navigator skills' own SKILL.md files are updated in T15

## Dependencies

- T05 (Build only the pages whose inputs changed)
