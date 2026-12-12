# T07 - Convert OrgDocument to the New Naming

**Task ID**: T07
**Phase**: Phase 3 - Conversion
**Priority**: P0
**Estimated Effort**: 1.75 person-days (PERT 1/1.5/3, confidence 79%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: integration
**Created**: 2026-12-11
**Last Updated**: 2026-12-11

## Description

Use the extended migration-tools to convert every model tree in OrgDocument: the orgModel process folders and the model trees inside project folders (for example PRJ-08's test-orgModel and older test fixtures as decided in T01). Update links from project documents into orgModel. Resolve the name clashes found in T01.

## Detailed Requirements

- **Requirements**: R-006, R-002, R-013, R-003, R-017 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-002 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] Every model folder in OrgDocument is named by index only — *Done when: Search finds no NN - Name process folder or NN-NameBoundary folder in model trees*
- [ ] Every relative link in OrgDocument resolves after the conversion — *Done when: Link check output recorded*
- [ ] Every model name from before the conversion is in the converted tree's main.md headings and metadata — *Done when: Comparison recorded*
- [ ] Project folders keep their names — *Done when: OrgDocument/projects listing unchanged*

## Deliverables

- Converted OrgDocument
- Conversion report in artifacts/Testing

## Dependencies

- T04 - Update Other Skills for the New Naming
- T06 - Extend migration-tools to Convert Older Trees

## Notes

- From T05: PRJ-08's `test-orgModel` fails HN-5 today (5 files at 260–284 characters with a 100-character clone folder). After conversion the longest path should be 231 characters; run `check_path_length.py` on it and on `OrgDocument/orgModel` after converting.

- From T06: the dry run on a copy found no blocking problems. Run `convert_naming.py OrgDocument/orgModel --fix-links-in OrgDocument` and the same for PRJ-08's `test-orgModel` (preview first). `OrgDocument/instructions.md` describes the old naming with illustrative paths (`orgModel/04 - Cementing Service Request/...`) that are not real links; update that text by hand.

## Risks

- Other branches (PRJ-08) still use the old folder names and conflict on merge — *Mitigation: Convert on this branch, which already holds PRJ-08's work, and resume PRJ-08 from it*
