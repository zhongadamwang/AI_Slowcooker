# T18 - Render a scene on the stage

**Task ID**: T18  
**Phase**: Phase 3 - The Page  
**Priority**: P0-Critical  
**Estimated Effort**: 3.33 person-days (PERT 2/3/6, confidence 64%)  
**Status**: Not Started  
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

- [ ] Every scene of the current orgModel renders with each participant's figure
- [ ] No two figures overlap in any scene

## Dependencies

- T14 (Derive participant roles and the items passed)
- T16 (Figure sets: core, contract, default and this organization's set)
- T17 (Assemble the single-page navigator)
