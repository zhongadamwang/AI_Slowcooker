# T14 - Make Map Updates Routine

**Task ID**: T14  
**Phase**: Phase 4 - Maintenance, Validation & Release  
**Priority**: P0  
**Estimated Effort**: 1.67 person-days (PERT 1/1.5/3, confidence 84%)  
**Status**: Completed  
**Assigned**: Unassigned  
**Category**: deployment  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-14  
**Completed**: 2026-12-14

## Description

Combine the metadata refresh, the data builder and the page update into one documented step so the page can be brought up to date after an orgModel change, in the way chosen for OQ-2.

## Detailed Requirements

- **Requirements**: R-020, R-021 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-008 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] After adding an entity participant to an orgModel collaboration.md, running the documented update step shows the new entity on the page — *Done when: Demonstrated end to end*
- [x] The update step meets the ease-of-update check agreed in T01 — *Done when: Check recorded*

## Progress

- 2026-12-13: Started while T13 waits for the owner's walkthrough (T14 depends only on T04, T07 and T09).
  - **Update step**: `build_map_page.py --refresh --out [page]` refreshes every process's `hierarchy-metadata.json` and the orgModel index (`build_metadata.py --index`), then rebuilds the page. One command replaces the two in the earlier instructions (DD-008). If the refresh fails, no page is written and the exit code is 1.
  - **Instructions**: `org-model-map/SKILL.md` step 3 (skill 2.5.0); `orgmodel-update` step 5 points to it, which covers the risk below.
  - **Demonstrated end to end** (`test_map_page.UpdateStepTest`): on a copy of the real orgModel, an entity participant "Skill Ledger" added to `01/collaboration.md` is missing from the page built without `--refresh` and present after `--refresh`. Run on the real orgModel, the command changed nothing but the page's build time.
  - **Open**: the ease-of-update check. Per DD-009 it is the owner's sign-off at M6 after running the step once, recorded in the T15 report.

## Deliverables

- Update script or command
- Update instructions

## Dependencies

- T04 - Update Related Skills for Schema 1.3
- T07 - Build the Map Data Builder
- T09 - Build Page Shell and Hierarchy View

## Risks

- Someone edits the orgModel and forgets the update — *Mitigation: Run the update from orgmodel-update (T04) or document it in the orgModel workflow*

## Owner Check (2026-12-14)

The owner ran the update step and found the map right: "I ran the update step and the map looks right". Recorded in the [validation report](../artifacts/Testing/validation-report.md) (SC-008, R-021).
