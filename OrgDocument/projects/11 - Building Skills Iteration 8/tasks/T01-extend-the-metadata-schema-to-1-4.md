# T01 - Extend the Metadata Schema to 1.4

**Task ID**: T01
**Phase**: Phase 1 - Metadata and Scripts
**Priority**: P0
**Estimated Effort**: 1.13 person-days (PERT 0.75/1/2, confidence 80%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: development
**Created**: 2026-12-14
**Last Updated**: 2026-12-14  
**Started**: 2026-12-14  
**Completed**: 2026-12-14

## Description

Add nodes.[id].disposition (decomposed, planned, leaf-by-decision, out-of-scope), nodes.[id].disposition_rationale (required unless decomposed) and an owner field for business classes to hierarchy-metadata.json schema 1.4. Keep domain_class a single class name, keep status "available" meaning no disposition recorded, and keep schema 1.3 files valid. Update metadata_schema.py, the schema reference and test_metadata_schema.py.

## Detailed Requirements

- **Requirements**: R-002, R-003, R-004, R-011, R-013, R-037, R-044 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-003, SC-008 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] metadata_schema.py accepts the four disposition values and rejects any other — *Done when: New tests in test_metadata_schema.py pass*
- [x] A non-decomposed disposition with no rationale is rejected — *Done when: A test covers it*
- [x] Every schema 1.3 hierarchy-metadata.json in OrgDocument/orgModel still validates — *Done when: metadata_schema.py run on 01, 02 and 03 reports valid*
- [x] The schema reference documents the new fields, their meaning and the status "available" mapping — *Done when: references/hierarchy-metadata-schema.md updated*

## Outcome

- `metadata_schema.py` accepts schema 1.2, 1.3 and 1.4 and checks the 1.4 fields: `disposition` (control nodes only, one of four values, matching its status), `disposition_rationale` (required unless decomposed), `carry_down_exclusions` (decomposed nodes only, each with a class and a reason), top-level `domain_classes` (owner must be a control or entity of the same model) and `hierarchy_statistics.disposition_counts`. New helpers `disposition_of()` and `disposition_counts()` read a missing disposition as "not recorded" (status `available`) or decomposed.
- `test_metadata_schema.py`: 21 new tests (example is 1.4, 1.3 compatibility, each disposition rule, ownership rules, a list `domain_class` rejected, and every `OrgDocument/orgModel/*/hierarchy-metadata.json` still valid).
- The schema reference documents the fields, the disposition table, the status pairing, a new "Domain Classes and Ownership" section, update and rollback rules, and the 1.4 version entry; its example document is now 1.4.
- Design decisions DD-001 to DD-003 in [design-decisions.md](../artifacts/Analysis/design-decisions.md).
- Checks: hierarchy-management tests 55/55; org-model-map 35, hierarchy-validation 15, migration-tools 11 and orchestrator 30 tests pass; suite 102/102; gate lint 43/43; models 01, 02 and 03 metadata valid and `build_metadata.py --check` unchanged.
- `build_metadata.py` still writes schema 1.3; writing the 1.4 fields is T02.

## Deliverables

- `.github/skills/edps-hierarchy-management/scripts/metadata_schema.py`
- `.github/skills/edps-hierarchy-management/scripts/test_metadata_schema.py`
- `.github/skills/edps-hierarchy-management/references/hierarchy-metadata-schema.md`

## Dependencies

- None

## Risks

- Existing metadata stops validating — *Mitigation: Run the validator on all three processes before and after*
