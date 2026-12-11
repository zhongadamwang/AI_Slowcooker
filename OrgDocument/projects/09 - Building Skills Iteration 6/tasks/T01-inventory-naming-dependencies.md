# T01 - Inventory Naming Dependencies

**Task ID**: T01
**Phase**: Phase 1 - Inventory & Convention
**Priority**: P0
**Estimated Effort**: 1.83 person-days (PERT 1/1.5/3, confidence 63%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: research
**Created**: 2026-12-11
**Last Updated**: 2026-12-11

## Description

Review the whole OrgDocument folder and every skill for places that build, parse or link to model folder names: folder patterns in scripts, folder fields in hierarchy-metadata.json and hierarchy-index.json, IDs derived from folder names (for example org-model-map model ids), relative links in main.md files and project documents that point into orgModel, skill documentation and examples, and test fixtures. Verify the assumption that everything a folder name carries is also in the metadata files.

## Detailed Requirements

- **Requirements**: R-004, R-005, R-003, R-007 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-006, SC-002 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] An inventory lists every file in OrgDocument and .github/skills that depends on model folder names, with what each dependency is (pattern, folder field, derived id, link, example) — *Done when: inventory.md in artifacts/Analysis, with the search commands used so it can be repeated*
- [ ] The R-004 assumption is confirmed or refuted for each kind of information a folder name carries today — *Done when: Each gap found is listed with how T02 will close it*
- [ ] The empty untracked folder '01 - Skill Development Process 2' and any other name clash under the new naming are listed with a proposed resolution — *Done when: Listed in the inventory*

## Deliverables

- artifacts/Analysis/inventory.md

## Dependencies

- None

## Risks

- A dependency is missed and breaks after the rename — *Mitigation: Search by several patterns (NN - Name, NN-NameBoundary, folder fields, link targets) and re-run the search after T07*
