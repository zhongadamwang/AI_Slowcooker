# T11 - Build Focus and Exploration

**Task ID**: T11  
**Phase**: Phase 3 - Map Web Page  
**Priority**: P0  
**Estimated Effort**: 4.11 person-days (PERT 2.5/3.5/7, confidence 71%)  
**Status**: Completed  
**Started**: 2026-12-11  
**Completed**: 2026-12-11  
**Actual Effort**: under 1 day  
**Assigned**: Unassigned  
**Category**: development  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-11

## Description

Implement model selection in the relationship view: the selected bubble enlarges, related models shrink into a shared level, boundaries and relationship lines stay visible, the selection stays in step with the tree, and the user can continue by selecting another model.

## Detailed Requirements

- **Requirements**: R-008, R-009, R-010, R-011, R-012, R-016 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-005, SC-006 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] Selecting a model enlarges its bubble and shrinks the models T01 defined as related — *Done when: UI test*
- [x] While a model is selected, all boundaries and relationship lines of the level remain visible — *Done when: UI test*
- [x] Selecting another model moves the focus to it without reloading or returning to the start — *Done when: UI test*
- [x] A selection made in either view is shown in the other — *Done when: UI test*

## Deliverables

- Focus and exploration behaviour

## Dependencies

- T09 - Build Page Shell and Hierarchy View
- T10 - Build the Relationship View

## Risks

- Animation glitches when switching quickly — *Mitigation: Cancel in-flight transitions on new selection*

## Outcome

Built to DD-011, which replaced "related models shrink into a shared level" with named rings (SCOPE-CHG-001).

- **Code**: `targetFor`, `ringsFor`, `focusBubbles` and `focusScene` in [`map-scene.js`](../../../../.github/skills/edps-org-model-map/assets/map-scene.js); selection, level tabs, Esc and the springy move (720 ms; none when the system asks for reduced motion) in [`map-page.js`](../../../../.github/skills/edps-org-model-map/assets/map-page.js).
- **Criterion 1**: the selected model springs to the centre and grows; its parent (top), siblings and the branches or ancestors its relationships reach become small named rings, and no other model is shown. `FocusTest` checks this for every model of the sample, the fixture and the real orgModel against an independent Python version of the DD-011 rule (focused radius more than 3 times any ring's). In the browser, focusing *Pricing* shows rings *Order Handling* (parent), *Warehouse* (branch) and *Order Fulfilment* (ancestor), as in the approved mockup.
- **Criterion 2**: every box of the focused model and of each ring is drawn, and every relationship of the focused model's entities is on exactly one line (test). Pricing shows 8 boxes and 3 lines.
- **Criterion 3**: browser test with no reload: *Pricing* → click the *Warehouse* ring → Warehouse focused (rings Order Fulfilment, Order Handling); Esc → Level 2 overview; click the *Escalations* bubble → focused; clicking the *Order Handling* submodel icon inside Order Fulfilment focuses it; the Level 0 tab focuses Organisation and the Level 1 tab returns to the overview.
- **Criterion 4**: each step above highlighted the same model in the tree, and a tree click focuses in the view (T09). No console errors.
- **Also**: ring labels are shortened to stay inside the view (full name on hover).
- **Tests**: `test_map_page.py` has 11 tests (2 new focus tests).
- **Left for T12/T13**: entity and line cards, cross-boundary highlighting, ghost chips.
