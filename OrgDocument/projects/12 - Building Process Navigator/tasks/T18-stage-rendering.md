# T18 - Render a scene on the stage

**Task ID**: T18  
**Phase**: Phase 3 - The Page  
**Priority**: P0-Critical  
**Estimated Effort**: 3.33 person-days (PERT 2/3/6, confidence 64%)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-24  
**Last Updated**: 2026-12-24

## Description

Draw a scene as the design specifies: each participant with its figure and label, boxes as rooms, entities as objects, laid out by the design's rules.

## Objectives

- Any scene can be shown, still, on the stage

## Detailed Requirements

Covers R-001, R-004, R-005, R-015 (goals SC-003).

- **FR-18.1**: Layout from the design's rules, for every scene in the current orgModel
- **FR-18.2**: Labels readable; no overlapping figures
- **FR-18.3**: Keyboard focus and text alternatives for each figure

## Acceptance Criteria

- [x] Every scene of the current orgModel renders with each participant's figure
- [x] No two figures overlap in any scene

## Dependencies

- T14 (Derive participant roles and the items passed)
- T16 (Figure sets: core, contract, default and this organization's set)
- T17 (Assemble the single-page navigator)

## Completion Notes (2026-12-24)

**Actual effort**: about 1 hour (estimate 3.33 person-days).

- `edps-process-navigator` 0.8.0: `assets/navigator-stage.js` (pure layout: lanes in declaration order, all one width up to 120 units, rooms for boxes side by side, figure scale from the lane width down to 60 %, wider scrolling stage below that, staggered names when crowded) and `stageMarkup`/`renderScene` in `assets/navigator-page.js` (rooms with signs, lifelines, floor, figures from the figure set, wrapped names, a focus ring and text alternative for each figure, Step inside signs that open sub-scenes, "This model has no flow yet" for an empty model).
- **Design change**: the design note gave outside lanes 100 units and room lanes the rest, which left 62-unit room lanes and overlapping 80 % figures in 17-participant scenes. All lanes now share the width equally and figures scale to the lane; the [scene design note](../artifacts/Design/scene-design.md) is updated.
- `scripts/test_navigator_stage.py`: 9 tests (no overlap and on-stage for 10 made-up scenes from 1 to 31 participants, rooms, scaling and scrolling, staggered names, text alternatives and focus, rooms and signs, escaping, empty scene).
- Current orgModel: all 14 scenes draw every participant (172 figures), with no overlapping pair; the 17-participant scenes get 67-unit lanes and figures at 65 %; 01/01 shows its two rooms; checked in light and dark in headless Chrome. `OrgDocument/orgModel/process-navigator.html` rebuilt.
- `run_suite.py`: 111 of 111.

