# T08 - Design the Map Interaction and Look

**Task ID**: T08  
**Phase**: Phase 2 - Map Data & Design  
**Priority**: P0  
**Estimated Effort**: 4.0 person-days (PERT 2/3/6, confidence 63%)  
**Status**: Completed  
**Started**: 2026-12-10  
**Completed**: 2026-12-11  
**Actual Effort**: about 1 day over two calendar days, plus the owner's two walkthroughs  
**Assigned**: Unassigned  
**Category**: design  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-11

## Description

Design the two-view layout and the exploration behaviour: the tree beside the relationship view, the bubble enlarging and related models shrinking into a shared level, boundaries and lines staying visible, entity property reveal, cross-boundary highlighting, and the game-like but simple feel. Produce a clickable mockup and walk through it with the project owner.

## Detailed Requirements

- **Requirements**: R-007, R-009, R-010, R-011, R-012, R-013, R-015, R-016, R-017, R-018, R-019 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-005, SC-007 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] A clickable mockup shows every interaction in R-009 to R-016 on sample data — *Done when: Mockup saved in artifacts/UI Prototype or Documentation*
- [x] The project owner has walked through the mockup and the feedback is recorded with a decision for each item — *Done when: Feedback log saved*
- [x] The design states what technical detail is deliberately hidden (R-019) — *Done when: Section present in the design notes*

## Deliverables

- Interaction and visual design notes
- Clickable mockup
- Walkthrough feedback

## Dependencies

- T01 - Resolve Remaining Open Questions

## Risks

- Game-like visuals add complexity — *Mitigation: Check each effect against R-018 and R-019 during the walkthrough*

## Progress

- 2026-12-10: Owner chose ghost class chips for single-ended relationships, springy zoom transitions as the only game-like touch, a bright and rounded look, and rich sample data.
- 2026-12-10: [Design notes](../artifacts/Documentation/map-design.md), [sample data](../artifacts/Sample%20Data/sample-map-data.json) and the [clickable mockup](../artifacts/Documentation/mockup/org-model-map-mockup.html) done. Each interaction I-1 to I-10 was checked in a browser. Map data format 1.0 gained a Model `boundary` field so a submodel can be drawn inside its box.
- 2026-12-11: Walkthrough round 1 logged: 8 Keep, 2 Change (I-1, I-2); R-019 failed (unrelated model bubbles). Recorded as DD-010, DD-011 and SCOPE-CHG-001; data format 2.0; sample data, mockup and design notes revised and checked in a browser.
- 2026-12-11: Round 2: I-1 and I-2 Keep, R-019 Pass. M3 reached.

## Outcome

- **Criterion 1**: the [clickable mockup](../artifacts/Documentation/mockup/org-model-map-mockup.html) shows every interaction in R-009 to R-016 on [rich sample data](../artifacts/Sample%20Data/sample-map-data.json) (map data format 2.0).
- **Criterion 2**: the owner walked through it twice; [map-design-feedback.md](../artifacts/Documentation/map-design-feedback.md) records a decision for every item. Round 1 gave 8 Keep and 2 Change and failed R-019; the changes became DD-010, DD-011 and [SCOPE-CHG-001](../artifacts/Changes/2026-12-11-SCOPE-CHG-001-map-levels-and-focus-view.md). Round 2 approved them.
- **Criterion 3**: [map-design.md](../artifacts/Documentation/map-design.md) has the section "Deliberately Hidden Technical Detail (R-019)", which now also lists unrelated models.
- **Carried into T09–T13**: the Organisation model at Level 0 (DD-010); the focused-model view with named rings and one line per entity and target (DD-011); ghost chips; springy zoom as the only game-like effect; the bright, rounded look.
