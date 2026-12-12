# T02 - Specify the Index-Only Naming Convention

**Task ID**: T02
**Phase**: Phase 1 - Inventory & Convention
**Priority**: P0
**Estimated Effort**: 1.0 person-days (PERT 0.5/1/1.5, confidence 84%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: design
**Created**: 2026-12-11
**Last Updated**: 2026-12-11  
**Started**: 2026-12-11  
**Completed**: 2026-12-11

## Description

Write the convention the skills and the converter follow: process and sub-model folders named by 2-digit index only (DD-001, DD-002); how a sub-model folder is recognised (exactly two digits); where the model name lives (main.md heading format and hierarchy-metadata.json fields); the generated number-to-name index (file name, place, format, who writes it; DD-004); the path-length rule (10 sub-model levels with a 100-character clone path within 260 characters; DD-005); and how each gap found in T01 is closed.

## Detailed Requirements

- **Requirements**: R-002, R-010, R-011, R-012, R-013, R-015, R-016, R-003 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-002, SC-005, SC-007 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] A naming convention document covers folder names, recognition rule, main.md heading, number-to-name index and path-length rule, each with an example — *Done when: naming-convention.md in artifacts/Analysis, reviewed against DD-001 to DD-006*
- [x] The hierarchy-metadata.json schema notes say which field holds the model name and the folder, and whether the schema version changes — *Done when: Schema change recorded in the convention, or 'no change' stated with the reason*
- [x] Every gap from T01 has a stated resolution — *Done when: Each T01 gap links to a section of the convention*

## Deliverables

- artifacts/Analysis/naming-convention.md

## Dependencies

- T01 - Inventory Naming Dependencies

## Risks

- A schema change ripples into PRJ-08's org-model-map — *Mitigation: Check org-model-map ids against the convention in T01 and T02; keep ids from metadata, not folder names*

## Outcome

[naming-convention.md](../artifacts/Analysis/naming-convention.md) defines the rules for T03 to T07:
- **Folder names:** `NN` for process folders and sub-model folders. A folder is recognised as a model folder when its name matches `^\d{2}$` (and, for a sub-model, it holds a `collaboration.md`). Old-style folders are reported with a pointer to the converter.
- **Model names:** each model's name lives in its `main.md` heading (`# NN - Name`) and in the metadata. Tools never take a name from a folder name.
- **Indexes:** a per-process `hierarchy-index.md`, plus a new whole-tree `orgModel/hierarchy-index.md`.
- **Parent link:** every sub-model needs a `%% Decomposition:` comment in its parent's `collaboration.md`.
- **Boundary ids:** new ids take the form `BND-[path]-[ParticipantId]`. When `main.md` has no Boundary ID, the loader falls back to the boundary's path.
- **Path length:** a file's path inside its model folder must be 80 characters or less. With that limit, 10 levels fit when the repository is cloned to a folder path of up to 100 characters.
- **Conversion rules:** set out for T06.
- **Schema:** `hierarchy-metadata.json` stays at version 1.3.

Each gap G-1 to G-5 is mapped to a section of the convention. The project owner reviews the convention at M1 before skill changes start.
