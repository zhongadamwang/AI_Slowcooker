# T04 - Update Other Skills for the New Naming

**Task ID**: T04
**Phase**: Phase 2 - Skills
**Priority**: P0
**Estimated Effort**: 3.5 person-days (PERT 2/3/6, confidence 71%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: development
**Created**: 2026-12-11
**Last Updated**: 2026-12-11  
**Started**: 2026-12-11  
**Completed**: 2026-12-11

## Description

Update every other skill found in T01 (expected: hierarchy-validation, documentation-automation, change-impact-analysis, edps-compliance, orgmodel-update, project-document-management, domain-alignentities, org-model-map, model-validatealignment examples and fixtures, the orchestrator test, and the skills README) so their scripts, documentation, examples and fixtures use index-only folders.

## Detailed Requirements

- **Requirements**: R-007, R-011 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-003 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] Every skill item listed in the T01 inventory is updated or marked as not needing a change, with the reason — *Done when: Inventory checklist complete*
- [x] All skill unit tests and the integration suite pass — *Done when: Suite report in artifacts/Testing*
- [x] Searching .github/skills for the old patterns finds only descriptions of older trees — *Done when: Search output recorded*

## Deliverables

- Updated skills
- Integration suite report

## Dependencies

- T03 - Update hierarchy-management for Index-Only Folders

## Notes

- Done early in T03: the builder fixtures in `hierarchy-validation/scripts/test_check_box_boundaries.py` and `org-model-map/scripts/test_build_map_data.py` already use index-only names.

## Risks

- org-model-map ids change and break PRJ-08's pages — *Mitigation: Rebuild PRJ-08's pages and run its tests as part of this task*

## Outcome

All skills except `migration-tools` (T06) now use index-only folders. The checklist, the old-name search and the test results are in [T04-skills-update-report.md](../artifacts/Testing/T04-skills-update-report.md).

- **Script**: `model-validatealignment`'s loader gives a boundary without a `Boundary ID` its path (`01/02`) as id instead of its folder name (G-3).
- **Example trees**: the kebab-case fixture and example trees in `model-validatealignment`, `usecase-generatemodel` and `ui-generatemodel` are now `01`, `01/01`, `01/01/01` (DD-008); all 5 fixtures still match their expected reports.
- **Documentation**: 15 skills and the skills README updated. Renaming a participant no longer renames a folder (`change-impact-analysis`); names come from `main.md` headings (`documentation-automation`); HN-1 is `^\d{2}$` and HV-1 uses the `%% Decomposition:` comment (`hierarchy-validation`).
- **Tests**: all skill unit tests pass, the suite passes 99/99 and 43/43 gates lint clean.
- **Left for T07**: 4 links in `ui-generatemodel`, `screen-generateinventory` and the alignment contract point at the real `02 - UI Prototype Skill Development Process` folder; T07's conversion rewrites them.
