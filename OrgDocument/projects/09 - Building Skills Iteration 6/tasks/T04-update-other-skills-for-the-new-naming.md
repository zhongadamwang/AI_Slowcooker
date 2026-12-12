# T04 - Update Other Skills for the New Naming

**Task ID**: T04
**Phase**: Phase 2 - Skills
**Priority**: P0
**Estimated Effort**: 3.5 person-days (PERT 2/3/6, confidence 71%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: development
**Created**: 2026-12-11
**Last Updated**: 2026-12-11

## Description

Update every other skill found in T01 (expected: hierarchy-validation, documentation-automation, change-impact-analysis, edps-compliance, orgmodel-update, project-document-management, domain-alignentities, org-model-map, model-validatealignment examples and fixtures, the orchestrator test, and the skills README) so their scripts, documentation, examples and fixtures use index-only folders.

## Detailed Requirements

- **Requirements**: R-007, R-011 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-003 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] Every skill item listed in the T01 inventory is updated or marked as not needing a change, with the reason — *Done when: Inventory checklist complete*
- [ ] All skill unit tests and the integration suite pass — *Done when: Suite report in artifacts/Testing*
- [ ] Searching .github/skills for the old patterns finds only descriptions of older trees — *Done when: Search output recorded*

## Deliverables

- Updated skills
- Integration suite report

## Dependencies

- T03 - Update hierarchy-management for Index-Only Folders

## Notes

- Done early in T03: the builder fixtures in `hierarchy-validation/scripts/test_check_box_boundaries.py` and `org-model-map/scripts/test_build_map_data.py` already use index-only names.

## Risks

- org-model-map ids change and break PRJ-08's pages — *Mitigation: Rebuild PRJ-08's pages and run its tests as part of this task*
