# T09 - Build Page Shell and Hierarchy View

**Task ID**: T09  
**Phase**: Phase 3 - Map Web Page  
**Priority**: P0  
**Estimated Effort**: 2.25 person-days (PERT 1.5/2/4, confidence 84%)  
**Status**: Not Started  
**Assigned**: Unassigned  
**Category**: development  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-10

## Description

Create the web page in the delivery form chosen in T01, load the map data file, and build the hierarchy view: a model tree grouped by level, displayed beside the relationship view area, where selecting a model updates the shared selection.

## Detailed Requirements

- **Requirements**: R-002, R-007, R-008, R-021 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-006 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] Opening the page shows the model tree with every model from the data file under its level — *Done when: Checked against the data file*
- [ ] The tree and the relationship view area are visible side by side on a desktop screen — *Done when: Visual check*
- [ ] Selecting a model in the tree updates the selection used by the relationship view (per T01's OQ-4 answer) — *Done when: Manual or automated UI test*

## Deliverables

- Web page with hierarchy view

## Dependencies

- T07 - Build the Map Data Builder
- T08 - Design the Map Interaction and Look

## Risks

- Large trees become hard to read — *Mitigation: Collapse levels by default beyond the first two*
