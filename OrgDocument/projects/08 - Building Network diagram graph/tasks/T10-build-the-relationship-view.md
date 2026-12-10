# T10 - Build the Relationship View

**Task ID**: T10  
**Phase**: Phase 3 - Map Web Page  
**Priority**: P0  
**Estimated Effort**: 4.95 person-days (PERT 3/4/8, confidence 71%)  
**Status**: Not Started  
**Assigned**: Unassigned  
**Category**: development  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-10

## Description

Render a level in the relationship view: model bubbles with their submodels, box boundaries, the business entities inside each boundary, and relationship lines between entities.

## Detailed Requirements

- **Requirements**: R-003, R-004, R-005, R-006 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-002 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] For a selected level, every box boundary, submodel and business entity from the data file is drawn — *Done when: Count check on two levels*
- [ ] Every relationship between drawn entities appears as a line, including lines that cross boundaries — *Done when: Spot check against the data file*
- [ ] Actor, boundary-stereotype and control participants are not drawn as entities (DD-002) — *Done when: Visual check on a diagram containing all four types*

## Deliverables

- Relationship view

## Dependencies

- T07 - Build the Map Data Builder
- T08 - Design the Map Interaction and Look

## Risks

- Dense levels clutter — *Mitigation: Apply the layout rules from T08 and test on the largest existing diagram*
