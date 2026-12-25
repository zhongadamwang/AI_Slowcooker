# T26 - Document the navigator and close the project

**Task ID**: T26  
**Phase**: Phase 4 - Verify and Release  
**Priority**: P0-Critical  
**Estimated Effort**: 1.67 person-days (PERT 1/1.5/3, confidence 96%)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-24  
**Last Updated**: 2026-12-24

## Description

Finish the skill's documentation, tell the skills that change the orgModel to rebuild the navigator as they rebuild the map, and close the project with the owner's sign-off.

## Objectives

- The navigator is maintained like the map, and the project is closed

## Detailed Requirements

Covers R-011, R-014, R-016 (goals SC-001, SC-004).

- **FR-26.1**: SKILL.md workflow, inputs, outputs, quality checks
- **FR-26.2**: Rebuild step next to the map's in the skills that update the orgModel
- **FR-26.3**: Project close-out: tracking, change records, owner sign-off

## Acceptance Criteria

- [x] A reader can build and open the navigator from the SKILL.md alone
- [x] The owner signs off the project

## Dependencies

- T25 (Walk through the navigator with the owner)

## Completion Notes (2026-12-24)

**Actual effort**: about 30 minutes (estimate 1.67 person-days).

- `edps-process-navigator` 1.0.0: SKILL.md opens with a Quick Start (build with `build_navigator_page.py --refresh`, open the file; run as written, the hierarchy metadata stayed unchanged), and adds Quality Checks; its Integration names `edps-orgmodel-update` as the skill that rebuilds the page (FR-26.1).
- `edps-orgmodel-update` 1.4.0: its metadata refresh step rebuilds the navigator after the map and checks the figure set for new entities (FR-26.2).
- Skills `README.md` and `INDEX.md` (2.11.0): the navigator's entries describe the finished skill.
- [Change summary](../artifacts/Documentation/change-summary.md): what the project built, skill and orgModel changes, decisions, requirements and goals, known limits, effort and the checks at close (FR-26.3).
- Checks at close: `run_suite.py` 114 of 114; navigator gate PASSED 6 of 6; `check_figures.py --strict` 45 of 45 entities.
- **Owner's sign-off**: given 2026-12-24 ("Yes", to "Do you sign off the project?"). PRJ-12 is Complete.

