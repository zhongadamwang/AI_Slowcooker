# T07 - Convert OrgDocument to the New Naming

**Task ID**: T07
**Phase**: Phase 3 - Conversion
**Priority**: P0
**Estimated Effort**: 1.75 person-days (PERT 1/1.5/3, confidence 79%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: integration
**Created**: 2026-12-11
**Last Updated**: 2026-12-11  
**Started**: 2026-12-11  
**Completed**: 2026-12-11

## Description

Use the extended migration-tools to convert every model tree in OrgDocument: the orgModel process folders and the model trees inside project folders (for example PRJ-08's test-orgModel and older test fixtures as decided in T01). Update links from project documents into orgModel. Resolve the name clashes found in T01.

## Detailed Requirements

- **Requirements**: R-006, R-002, R-013, R-003, R-017 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-002 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] Every model folder in OrgDocument is named by index only — *Done when: Search finds no NN - Name process folder or NN-NameBoundary folder in model trees*
- [x] Every relative link in OrgDocument resolves after the conversion — *Done when: Link check output recorded*
- [x] Every model name from before the conversion is in the converted tree's main.md headings and metadata — *Done when: Comparison recorded*
- [x] Project folders keep their names — *Done when: OrgDocument/projects listing unchanged*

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

## Outcome

OrgDocument is converted. The full record is in [T07-conversion-report.md](../artifacts/Testing/T07-conversion-report.md).

- **orgModel** (`OrgDocument/orgModel`): now `01`, `02`, `03`, with new `hierarchy-index.md`/`.json` files.
- **PRJ-08 sample** (`test-orgModel`): now `01/01`.
- **Converter run:** previewed first, then applied. Every check passed.
- **Links:** 1085 relative links before, 1100 after. No link broke, and 6 example links are no longer broken.
- **Model names:** all 6 are kept.
- **Project folders:** unchanged.
- **HN-5 path check:** passes on both trees. The longest paths are now 148 and 231 characters.
- **By hand:** updated the text in skills and `instructions.md` that the converter correctly leaves alone.
- **PRJ-08 map pages:** rebuilt. They differ from the old pages only in paths and timestamps.
- **Tests:** all skill tests pass, the suite passes 101/101, and 43/43 gates lint clean.
