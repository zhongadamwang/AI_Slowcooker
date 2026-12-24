# T15 - Design the scene with the owner

**Task ID**: T15  
**Phase**: Phase 2 - Look and Feel  
**Priority**: P0-Critical  
**Estimated Effort**: 2.75 person-days (PERT 1.5/2.5/5, confidence 52%)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-24  
**Last Updated**: 2026-12-24

## Description

Decide how a scene looks and plays before the page is built: the stage layout (participants placed by stereotype, boxes as rooms, entities as objects), the game-style look, the step caption, the playback controls, and how alt/else, opt and loop blocks are played. Produce a design note and a static mock of one real scene for the owner to approve.

## Objectives

- An approved design the page tasks build to

## Detailed Requirements

Covers R-002, R-003, R-008, R-016 (goals SC-006).

- **FR-15.1**: Stage layout rules that work from 4 to about 15 participants
- **FR-15.2**: Decision on playing alt/opt/loop blocks (open question in goals.md)
- **FR-15.3**: Works on a laptop screen and a projector; readable without colour alone; light and dark
- **FR-15.4**: Static mock of model 01/03 built from its real data

## Acceptance Criteria

- [x] The owner approves the design note and the mock
- [x] The note states how each of alt/else, opt and loop is played

## Dependencies

- T12 (Create the edps-process-navigator skill)

## Completion Notes (2026-12-24)

**Actual effort**: about 1.5 hours (estimate 2.75 person-days).

- Owner decisions: alt/opt/loop blocks are played as **the viewer picks, with defaults** (Next takes the `else` branch, plays every `opt`, plays a loop once with a badge); a **lane** layout; a **flat, side-on diorama** style.
- [Scene design note](../artifacts/Design/scene-design.md): page layout, stage layout rules for 4 to 17 participants (17 is today's largest scene, so FR-15.1's "about 15" is covered), rooms for boxes, figures, one step (spotlight, item arrows, caption), readability without colour, light and dark, branches and repeats, and what T13, T14, T16, T18, T19, T21 and T23 take from it.
- [Mock of model 01/03](../artifacts/Design/scene-mock-01-03.html): its 11 participants and 14 messages, steppable with Back, Next, the step dots and arrow keys; branch cards and the loop badge shown with examples from 01/05/02 and 01/01. Checked in light and dark and at 500 px width.
- The owner approved the note and the mock on 2026-12-24; the open question in goals.md is answered.

