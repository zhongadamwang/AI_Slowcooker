# T19 - Step through a scene

**Task ID**: T19  
**Phase**: Phase 3 - The Page  
**Priority**: P0-Critical  
**Estimated Effort**: 3.33 person-days (PERT 2/3/6, confidence 64%)  
**Status**: Not Started  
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

- [ ] Stepping forward through a scene and back again returns to its first state
- [ ] At each read or write step the item shown is the one in the scene data
- [ ] Every message of every scene can be reached

## Dependencies

- T18 (Render a scene on the stage)
