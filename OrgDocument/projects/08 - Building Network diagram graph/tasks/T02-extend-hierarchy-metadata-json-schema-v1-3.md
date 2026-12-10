# T02 - Extend hierarchy-metadata.json Schema (v1.3)

**Task ID**: T02  
**Phase**: Phase 1 - Decisions & Data Foundation  
**Priority**: P0  
**Estimated Effort**: 1.0 person-days (PERT 0.5/1/1.5, confidence 84%)  
**Status**: Not Started  
**Assigned**: Unassigned  
**Category**: design  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-10

## Description

Add the model information the map needs to the hierarchy-metadata.json schema in hierarchy-management/references/hierarchy-metadata-schema.md, keeping existing fields backward compatible: box_boundary per participant node (G-01), the process root as a node or a documented convention (G-04), optional domain_class on entity nodes (G-06), and box_boundary_count plus a note on how boundary_count differs (G-07).

## Detailed Requirements

- **Requirements**: R-001, R-002, R-003, R-004, R-005, R-015 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-002, SC-004 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] The schema reference documents schema_version 1.3 with box_boundary, root representation, domain_class and box_boundary_count, each with type, meaning and an example — *Done when: hierarchy-metadata-schema.md updated, with the example document at 1.3*
- [ ] A schema 1.2 file is still valid under 1.3 (all new fields optional or defaulted) — *Done when: The rule is stated in the schema reference and checked by a unit test or fixture*
- [ ] The difference between boundary_count (boundary-stereotype participants) and box_boundary_count (box boundaries) is stated in the schema reference — *Done when: Text present*

## Deliverables

- hierarchy-metadata-schema.md v1.3

## Dependencies

- None

## Risks

- Other skills break on new fields — *Mitigation: Keep fields optional; T04 checks every reader*
