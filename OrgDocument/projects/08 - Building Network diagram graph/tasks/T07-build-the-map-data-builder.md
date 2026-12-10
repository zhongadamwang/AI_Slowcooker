# T07 - Build the Map Data Builder

**Task ID**: T07  
**Phase**: Phase 2 - Map Data & Design  
**Priority**: P0  
**Estimated Effort**: 3.33 person-days (PERT 2/3/6, confidence 76%)  
**Status**: Not Started  
**Assigned**: Unassigned  
**Category**: development  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-10

## Description

Write the builder that reads the orgModel index, each hierarchy-metadata.json and the domain-model.md class diagrams, and writes the map data file in T06's format. It lists any entity it could not match to a class.

## Detailed Requirements

- **Requirements**: R-001, R-003, R-004, R-005, R-006, R-013, R-020 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-002, SC-003, SC-008 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] Run on the repository's orgModel, the builder writes a data file that validates against T06's format — *Done when: Validation passes*
- [ ] Every model, box boundary and business entity in the metadata appears in the data file — *Done when: Count check against the metadata files*
- [ ] An entity's properties equal its matching class's attributes, and its relationships equal that class's class-diagram relationships — *Done when: Spot-checked on at least three entities across two processes*
- [ ] Unmatched entities are listed in the builder's output instead of failing silently — *Done when: Shown with a fixture containing an unmatched entity*

## Deliverables

- Builder script and tests
- Generated map data file

## Dependencies

- T05 - Generate Metadata for Existing orgModel Processes
- T06 - Design the Map Data Format

## Risks

- Class-diagram parsing misses some relationship syntaxes — *Mitigation: Test against all existing domain-model.md files*
