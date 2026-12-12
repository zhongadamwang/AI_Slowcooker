# T14 - Make Map Updates Routine

**Task ID**: T14  
**Phase**: Phase 4 - Maintenance, Validation & Release  
**Priority**: P0  
**Estimated Effort**: 1.67 person-days (PERT 1/1.5/3, confidence 84%)  
**Status**: Not Started  
**Assigned**: Unassigned  
**Category**: deployment  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-10

## Description

Combine the metadata refresh, the data builder and the page update into one documented step so the page can be brought up to date after an orgModel change, in the way chosen for OQ-2.

## Detailed Requirements

- **Requirements**: R-020, R-021 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-008 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] After adding an entity participant to an orgModel collaboration.md, running the documented update step shows the new entity on the page — *Done when: Demonstrated end to end*
- [ ] The update step meets the ease-of-update check agreed in T01 — *Done when: Check recorded*

## Deliverables

- Update script or command
- Update instructions

## Dependencies

- T04 - Update Related Skills for Schema 1.3
- T07 - Build the Map Data Builder
- T09 - Build Page Shell and Hierarchy View

## Risks

- Someone edits the orgModel and forgets the update — *Mitigation: Run the update from orgmodel-update (T04) or document it in the orgModel workflow*
