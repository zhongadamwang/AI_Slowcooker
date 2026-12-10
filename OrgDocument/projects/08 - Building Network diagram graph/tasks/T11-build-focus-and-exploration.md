# T11 - Build Focus and Exploration

**Task ID**: T11  
**Phase**: Phase 3 - Map Web Page  
**Priority**: P0  
**Estimated Effort**: 4.11 person-days (PERT 2.5/3.5/7, confidence 71%)  
**Status**: Not Started  
**Assigned**: Unassigned  
**Category**: development  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-10

## Description

Implement model selection in the relationship view: the selected bubble enlarges, related models shrink into a shared level, boundaries and relationship lines stay visible, the selection stays in step with the tree, and the user can continue by selecting another model.

## Detailed Requirements

- **Requirements**: R-008, R-009, R-010, R-011, R-012, R-016 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-005, SC-006 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] Selecting a model enlarges its bubble and shrinks the models T01 defined as related — *Done when: UI test*
- [ ] While a model is selected, all boundaries and relationship lines of the level remain visible — *Done when: UI test*
- [ ] Selecting another model moves the focus to it without reloading or returning to the start — *Done when: UI test*
- [ ] A selection made in either view is shown in the other — *Done when: UI test*

## Deliverables

- Focus and exploration behaviour

## Dependencies

- T09 - Build Page Shell and Hierarchy View
- T10 - Build the Relationship View

## Risks

- Animation glitches when switching quickly — *Mitigation: Cancel in-flight transitions on new selection*
