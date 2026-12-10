# T12 - Build Entity Properties and Cross-Boundary Highlighting

**Task ID**: T12  
**Phase**: Phase 3 - Map Web Page  
**Priority**: P0  
**Estimated Effort**: 2.25 person-days (PERT 1.5/2/4, confidence 84%)  
**Status**: Not Started  
**Assigned**: Unassigned  
**Category**: development  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-10

## Description

Selecting a business entity reveals its properties; selecting a link between entities in different boundaries highlights both containing boundaries.

## Detailed Requirements

- **Requirements**: R-013, R-014, R-015 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-003, SC-004 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] Selecting an entity shows exactly the attributes of its matching domain-model class — *Done when: Checked on three entities*
- [ ] A relationship line between entities in different boundaries can be selected — *Done when: UI test*
- [ ] Selecting such a line highlights both boundaries that contain its two entities, and only those — *Done when: UI test*
- [ ] Lines between entities in the same boundary do not trigger boundary highlighting — *Done when: UI test*

## Deliverables

- Properties panel
- Cross-boundary highlighting

## Dependencies

- T11 - Build Focus and Exploration

## Risks

- Thin lines are hard to click — *Mitigation: Use a wider invisible hit area per T08*
