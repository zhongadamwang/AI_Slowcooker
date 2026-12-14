# T07 - Turn Model 02 into a Pointer

**Task ID**: T07  
**Phase**: Phase 3 - Models 02 and 03  
**Priority**: P1  
**Estimated Effort**: 1.12 person-days (PERT 0.75/1/2, confidence 70%)  
**Status**: Not Started  
**Assigned**: Unassigned  
**Category**: integration  
**Created**: 2026-12-13  
**Last Updated**: 2026-12-13

## Description

Replace model 02's content with a short pointer to the Design and Visualization child of model 01, keeping folder number 02. Update the links listed in T01 that should now point to the new place, and record which still point at 02.

## Detailed Requirements

- **Requirements**: R-006, R-011, R-003, R-004 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-002, SC-006 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] Model 02's main.md points to the Design and Visualization child and says why — *Done when: No placeholder diagrams remain in orgModel/02; the hierarchy index still lists 02*
- [ ] Every link from T01's list into model 02 resolves, and those that should move are updated — *Done when: A link check over OrgDocument finds no broken links*

## Deliverables

- orgModel/02 pointer
- Updated links

## Dependencies

- T06 - Model the Design and Visualization Child

## Risks

- Skills expect full model files in every model folder — *Mitigation: Check build_metadata and hierarchy-validation on the pointer early; raise a change if a skill blocks it*
