# T07 - Build the Map Data Builder

**Task ID**: T07  
**Phase**: Phase 2 - Map Data & Design  
**Priority**: P0  
**Estimated Effort**: 3.33 person-days (PERT 2/3/6, confidence 76%)  
**Status**: Completed  
**Started**: 2026-12-10  
**Completed**: 2026-12-10  
**Actual Effort**: under 1 day  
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

- [x] Run on the repository's orgModel, the builder writes a data file that validates against T06's format — *Done when: Validation passes*
- [x] Every model, box boundary and business entity in the metadata appears in the data file — *Done when: Count check against the metadata files*
- [x] An entity's properties equal its matching class's attributes, and its relationships equal that class's class-diagram relationships — *Done when: Spot-checked on at least three entities across two processes*
- [x] Unmatched entities are listed in the builder's output instead of failing silently — *Done when: Shown with a fixture containing an unmatched entity*

## Deliverables

- Builder script and tests
- Generated map data file

## Dependencies

- T05 - Generate Metadata for Existing orgModel Processes
- T06 - Design the Map Data Format

## Risks

- Class-diagram parsing misses some relationship syntaxes — *Mitigation: Test against all existing domain-model.md files*

## Outcome

- **Skill**: the builder became a new skill, [`org-model-map`](../../../../.github/skills/edps-org-model-map/SKILL.md) (S42 in the orchestrator's catalogue; owner's choice of location). It holds [`build_map_data.py`](../../../../.github/skills/edps-org-model-map/scripts/build_map_data.py), the format checker [`map_format.py`](../../../../.github/skills/edps-org-model-map/scripts/map_format.py), the tests, a gate, and the normative copy of the [format spec](../../../../.github/skills/edps-org-model-map/references/map-data-format.md).
- **Criterion 1**: run on the repository's orgModel, the builder writes [org-model-map-data.json](../artifacts/Testing/org-model-map-data.json), which `map_format.py` reports valid. The builder refuses to write an invalid result.
- **Criterion 2**: 3 models, 8 boundaries and 12 entities, equal to the counts in the three `hierarchy-metadata.json` files (checked by `RealOrgModelTest` and, with a decomposed hierarchy, by the fixture test).
- **Criterion 3**: properties, operations and relationships checked against their classes for Catalog, Invoice and OrderRecord (fixture process 1) and Account (fixture process 2), plus Report → Assessment and MetadataStore → HierarchyMetadata on the real orgModel. Real data has only one populated process, so the two-process check uses the fixture.
- **Criterion 4**: the fixture's AuditLog entity has no class; it appears in `warnings` and on stderr as `WARNING`. The real orgModel gives the 10 unmatched entities recorded in T05.
- **Risk check**: every class-diagram line in the repository's `domain-model.md` files is read without a warning; a test covers all 15 Mermaid arrow forms.
- **Found on the way**: the spec did not say what order `Model.entities` is in. It is now diagram order, like `boundaries` and `children`. The T08 sample data and the spec example both pass the checker.
- **Tests**: 14 in `test_build_map_data.py`; integration suite 98/98.
- **Later change (2026-12-11)**: [SCOPE-CHG-001](../artifacts/Changes/2026-12-11-SCOPE-CHG-001-map-levels-and-focus-view.md) moved the builder to map data format 2.0 (Organisation model at Level 0). Tests and gate updated; the real map data was rebuilt.
