# T01 - Extend the Metadata Schema to 1.4

**Task ID**: T01
**Phase**: Phase 1 - Metadata and Scripts
**Priority**: P0
**Estimated Effort**: 1.13 person-days (PERT 0.75/1/2, confidence 80%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: development
**Created**: 2026-12-14
**Last Updated**: 2026-12-14

## Description

Add nodes.[id].disposition (decomposed, planned, leaf-by-decision, out-of-scope), nodes.[id].disposition_rationale (required unless decomposed) and an owner field for business classes to hierarchy-metadata.json schema 1.4. Keep domain_class a single class name, keep status "available" meaning no disposition recorded, and keep schema 1.3 files valid. Update metadata_schema.py, the schema reference and test_metadata_schema.py.

## Detailed Requirements

- **Requirements**: R-002, R-003, R-004, R-011, R-013, R-037, R-044 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-003, SC-008 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] metadata_schema.py accepts the four disposition values and rejects any other — *Done when: New tests in test_metadata_schema.py pass*
- [ ] A non-decomposed disposition with no rationale is rejected — *Done when: A test covers it*
- [ ] Every schema 1.3 hierarchy-metadata.json in OrgDocument/orgModel still validates — *Done when: metadata_schema.py run on 01, 02 and 03 reports valid*
- [ ] The schema reference documents the new fields, their meaning and the status "available" mapping — *Done when: references/hierarchy-metadata-schema.md updated*

## Deliverables

- `.github/skills/hierarchy-management/scripts/metadata_schema.py`
- `.github/skills/hierarchy-management/scripts/test_metadata_schema.py`
- `.github/skills/hierarchy-management/references/hierarchy-metadata-schema.md`

## Dependencies

- None

## Risks

- Existing metadata stops validating — *Mitigation: Run the validator on all three processes before and after*
