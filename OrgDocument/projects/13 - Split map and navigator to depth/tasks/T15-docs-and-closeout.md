# T15 - Document the per-level pages and close the project

**Task ID**: T15  
**Phase**: Phase 5 - Verify and Release  
**Priority**: P0-Critical  
**Estimated Effort**: 1.67 person-days (PERT; calibrated 0.5–1.0 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

Update both skills' SKILL.md files, INDEX.md and README.md, raise versions, write the change summary and get the owner's sign-off.

## Objectives

- Close with the docs matching the scripts

## Detailed Requirements

Covers R-018, R-025, R-028 (goals SC-001, SC-002, SC-003, SC-004, SC-005, SC-006, SC-007).

- **FR-15.1**: SKILL.md quick starts run as written
- **FR-15.2**: Versions raised; INDEX and README updated
- **FR-15.3**: Change summary in artifacts/Documentation
- **FR-15.4**: Owner sign-off

## Acceptance Criteria

- [x] Every command in the SKILL.md files runs
- [x] run_suite.py and gate lint pass
- [x] The owner signs off: "Yes, I will sign off the project" (2026-12-25)

## Work Done (2026-12-25)

- **Docs**: `edps-process-navigator`'s page-build command gained the `--out` it now requires (it failed as written) and points to the per-level pages; `edps-org-model-map` describes its level data and names `edps-model-navigation` downstream; a project mention removed from `edps-orgmodel-update`; README rows for the map and navigator name the per-level formats.
- **Versions**: `edps-model-navigation` 0.5.0 → 1.0.0, `edps-org-model-map` 2.8.0 → 2.9.0, `edps-process-navigator` 1.0.0 → 2.0.0 (`--out` required), `edps-orgmodel-update` 1.5.0 → 1.5.1.
- **Commands run**: every command in the four changed SKILL.md files, with outputs in a scratch folder where they take `--out`; all exit 0. `build_navigation.py --refresh` rewrote nothing.
- **Checks**: run_suite 123/123; gate lint 45/45; S44 gate passes; unit tests 74 + 109 + 41 pass.
- **Change summary**: [change-summary.md](../artifacts/Documentation/change-summary.md).

## Dependencies

- T09 (edps-orgmodel-update runs the incremental build)
- T10 (Link each model folder to its pages)
- T13 (Measure the rebuild cost against a full rebuild)
- T14 (Walk through the per-level pages with the owner)
