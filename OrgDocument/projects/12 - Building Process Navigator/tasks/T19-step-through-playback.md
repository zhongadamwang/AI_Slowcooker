# T19 - Step through a scene

**Task ID**: T19  
**Phase**: Phase 3 - The Page  
**Priority**: P0-Critical  
**Estimated Effort**: 3.33 person-days (PERT 2/3/6, confidence 64%)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-24  
**Last Updated**: 2026-12-24

## Description

Play a scene one message per step with next and back: the sender and receiver are highlighted, the caption shows the message, and an input or deliverable moves between them with its icon. Blocks are played as the design decided.

## Objectives

- The audience follows a process at their own pace

## Detailed Requirements

Covers R-006, R-007, R-010, R-019, R-020 (goals SC-002).

- **FR-19.1**: Next, back and restart; keyboard arrows
- **FR-19.2**: Caption from the message label; item icon from the entity
- **FR-19.3**: alt/opt/loop shown as the design decided
- **FR-19.4**: Back restores the exact previous state

## Acceptance Criteria

- [x] Stepping forward through a scene and back again returns to its first state
- [x] At each read or write step the item shown is the one in the scene data
- [x] Every message of every scene can be reached

## Dependencies

- T18 (Render a scene on the stage)

## Completion Notes (2026-12-24)

**Actual effort**: about 1.5 hours (estimate 3.33 person-days).

- `edps-process-navigator` 0.9.0: `assets/navigator-play.js` (pure: the frames for the viewer's choices, with a choice frame where an alt or opt begins; defaults from the design, the else branch of an alt and playing an opt; the choices that reach any step; what each frame shows, so Back shows exactly the previous state) and, in `assets/navigator-page.js`, `frameMarkup` (spotlights, the arched arrow along the item's way, item badges, request and reply tokens) and `play` (Next, Back, Restart, arrow keys and Home, one dot per frame with diamonds for choices, branch cards, the loop badge, the caption with Input, Deliverable or what a reply carries, and the new badges).
- Short arcs between neighbouring lanes are kept high enough for the item to clear the arrowhead, and the loop badge's row is always reserved so the stage does not jump while presenting.
- `scripts/test_navigator_play.py`: 10 tests (defaults, frames for three sets of choices, every message reachable, choice options, items match the scene data, a reply carries only what was played, new and loop badges, forward then back, the input arrow's direction, an empty scene). The page's no-network test now allows `url(#id)`, which points inside the page (the arrowheads).
- Current orgModel: all 268 messages can be reached, every input and deliverable shown matches the scene data, and the 275 frames of the default paths draw without error; checked in headless Chrome on 01/03 (step 8, the reply's carried items), 01/05/02 (the alt's cards), 01/01 (a deliverable to GitHub, the loop badge), light and dark. `OrgDocument/orgModel/process-navigator.html` rebuilt.
- `run_suite.py`: 112 of 112.

