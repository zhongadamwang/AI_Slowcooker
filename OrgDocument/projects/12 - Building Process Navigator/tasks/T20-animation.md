# T20 - Animate a scene

**Task ID**: T20  
**Phase**: Phase 3 - The Page  
**Priority**: P1-High  
**Estimated Effort**: 2.33 person-days (PERT 1.5/2/4.5, confidence 76%)  
**Status**: Not Started  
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

- [ ] Play runs a scene to its end and pause stops at a step
- [ ] With reduced motion set, items appear without travelling

## Dependencies

- T19 (Step through a scene)
