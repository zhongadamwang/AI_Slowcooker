# T02 - Specify the Index-Only Naming Convention

**Task ID**: T02
**Phase**: Phase 1 - Inventory & Convention
**Priority**: P0
**Estimated Effort**: 1.0 person-days (PERT 0.5/1/1.5, confidence 84%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: design
**Created**: 2026-12-11
**Last Updated**: 2026-12-11

## Description

Write the convention the skills and the converter follow: process and sub-model folders named by 2-digit index only (DD-001, DD-002); how a sub-model folder is recognised (exactly two digits); where the model name lives (main.md heading format and hierarchy-metadata.json fields); the generated number-to-name index (file name, place, format, who writes it; DD-004); the path-length rule (10 sub-model levels with a 100-character clone path within 260 characters; DD-005); and how each gap found in T01 is closed.

## Detailed Requirements

- **Requirements**: R-002, R-010, R-011, R-012, R-013, R-015, R-016, R-003 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-002, SC-005, SC-007 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] A naming convention document covers folder names, recognition rule, main.md heading, number-to-name index and path-length rule, each with an example — *Done when: naming-convention.md in artifacts/Analysis, reviewed against DD-001 to DD-006*
- [ ] The hierarchy-metadata.json schema notes say which field holds the model name and the folder, and whether the schema version changes — *Done when: Schema change recorded in the convention, or 'no change' stated with the reason*
- [ ] Every gap from T01 has a stated resolution — *Done when: Each T01 gap links to a section of the convention*

## Deliverables

- artifacts/Analysis/naming-convention.md

## Dependencies

- T01 - Inventory Naming Dependencies

## Risks

- A schema change ripples into PRJ-08's org-model-map — *Mitigation: Check org-model-map ids against the convention in T01 and T02; keep ids from metadata, not folder names*
