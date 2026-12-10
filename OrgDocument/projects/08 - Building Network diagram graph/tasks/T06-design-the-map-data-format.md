# T06 - Design the Map Data Format

**Task ID**: T06  
**Phase**: Phase 2 - Map Data & Design  
**Priority**: P0  
**Estimated Effort**: 1.67 person-days (PERT 1/1.5/3, confidence 76%)  
**Status**: Not Started  
**Assigned**: Unassigned  
**Category**: design  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-10

## Description

Define the single data file the page reads: models (from hierarchy-metadata.json nodes), levels (derived from level, DD-005), box boundaries, business entities, their properties and relationships (from domain-model.md classes, DD-003), with stable IDs taken from the metadata (REC-003). Specify how related models are found, following T01's answer.

## Detailed Requirements

- **Requirements**: R-001, R-002, R-003, R-004, R-005, R-006, R-010, R-013, R-014 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-002, SC-003, SC-004 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] The format is documented with a field table and an example covering every entity in domain-concepts.md's Org Model Content area — *Done when: Spec saved in artifacts/Documentation*
- [ ] Each field states its source file and field (hierarchy-metadata.json, collaboration.md or domain-model.md) — *Done when: Source column complete*
- [ ] A cross-boundary relationship can be identified from the data alone (both entity boundaries are present) — *Done when: Shown in the example*

## Deliverables

- Map data format specification

## Dependencies

- T01 - Resolve Remaining Open Questions
- T02 - Extend hierarchy-metadata.json Schema (v1.3)

## Risks

- Format couples the page to orgModel internals — *Mitigation: Keep page-facing names (model, boundary, entity) and map them in the builder*
