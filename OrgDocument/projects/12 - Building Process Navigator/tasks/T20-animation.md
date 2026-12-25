# T20 - Animate a scene

**Task ID**: T20  
**Phase**: Phase 3 - The Page  
**Priority**: P1-High  
**Estimated Effort**: 2.33 person-days (PERT 1.5/2/4.5, confidence 76%)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-24  
**Last Updated**: 2026-12-24

## Description

Add play and pause: the scene runs by itself, with items travelling between figures, at a chosen speed. Uses the same steps as step-through, so pausing leaves the user at a step they can step from.

## Objectives

- A scene can run on its own while presenting

## Detailed Requirements

Covers R-008, R-009 (goals SC-006).

- **FR-20.1**: Play, pause and speed
- **FR-20.2**: Items travel along a path between figures
- **FR-20.3**: Respects the reduced-motion setting: steps without travel

## Acceptance Criteria

- [x] Play runs a scene to its end and pause stops at a step
- [x] With reduced motion set, items appear without travelling

## Dependencies

- T19 (Step through a scene)

## Completion Notes (2026-12-24)

**Actual effort**: about 45 minutes (estimate 2.33 person-days).

- `edps-process-navigator` 0.11.0: **▶ Play / ❚❚ Pause** (also Space) and a speed choice (½×, 1×, 2×). Playing uses the same frames as stepping: each frame stays for its dwell (longer for longer captions), a choice takes its highlighted card, and the scene stops at its last step; Pause, or any Next, Back, dot or card, stops on the current step. Going forward, the item rides the arc from the sender to the top, where it rests, and the arrow fades in; with `prefers-reduced-motion` the item appears at rest. `dwell` and `pointOn` are pure, in `navigator-play.js`.
- Tests: arc points and dwell timing (playback tests), the Play and speed controls in the page (22 in those two files).
- Headless Chrome with virtual time on 01/03: Play ran to "Step 14 of 14" and the button returned to ▶ Play; Pause after 9 s stopped at step 3 and the page still showed step 3 twenty seconds later; right after Next the item starts at Org Model (the sender), and with `--force-prefers-reduced-motion` it is already at rest. `OrgDocument/orgModel/process-navigator.html` rebuilt.
- `run_suite.py`: 112 of 112.

