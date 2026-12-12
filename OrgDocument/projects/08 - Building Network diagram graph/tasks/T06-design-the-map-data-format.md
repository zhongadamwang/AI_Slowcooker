# T06 - Design the Map Data Format

**Task ID**: T06  
**Phase**: Phase 2 - Map Data & Design  
**Priority**: P0  
**Estimated Effort**: 1.67 person-days (PERT 1/1.5/3, confidence 76%)  
**Status**: Completed  
**Assigned**: Project owner  
**Category**: design  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-10  
**Started**: 2026-12-10  
**Completed**: 2026-12-10  
**Actual Effort**: under 1 day (started and finished the same day)

## Description

Define the single data file the page reads: models (from hierarchy-metadata.json nodes), levels (derived from level, DD-005), box boundaries, business entities, their properties and relationships (from domain-model.md classes, DD-003), with stable IDs taken from the metadata (REC-003). Specify how related models are found, following T01's answer.

## Detailed Requirements

- **Requirements**: R-001, R-002, R-003, R-004, R-005, R-006, R-010, R-013, R-014 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-002, SC-003, SC-004 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] The format is documented with a field table and an example covering every entity in domain-concepts.md's Org Model Content area — *Done when: Spec saved in artifacts/Documentation*
- [x] Each field states its source file and field (hierarchy-metadata.json, collaboration.md or domain-model.md) — *Done when: Source column complete*
- [x] A cross-boundary relationship can be identified from the data alone (both entity boundaries are present) — *Done when: Shown in the example*

## Deliverables

- Map data format specification

## Dependencies

- T01 - Resolve Remaining Open Questions
- T02 - Extend hierarchy-metadata.json Schema (v1.3)

## Risks

- Format couples the page to orgModel internals — *Mitigation: Keep page-facing names (model, boundary, entity) and map them in the builder*

## Outcome

- Spec: [map-data-format.md](../artifacts/Documentation/map-data-format.md), format 1.0. It defines the top level, IDs, and the Source, Model, Level, Boundary, Entity, Property and Relationship tables, each with a source column. It also gives the class-resolution rule and the related-models rule (DD-006, as precomputed `linked_models`), and says how the data is embedded in the HTML (DD-008).
- The example covers ENT-001 to ENT-007. It includes a cross-boundary relationship (`Order -> Invoice`, both boundaries present), a cross-model one, a single-ended one and an unmatched entity. A consistency check confirmed the example: references resolve, the cross flags and linked models are correct, and the arrays are sorted.
- Finding for T08: with today's orgModel there are no lines between two entities, because both linked classes relate only to classes without entities. The data keeps single-ended relationships so that T08 can decide how to show them.
- A machine checker for the format is left to T07, whose acceptance criterion needs it.
