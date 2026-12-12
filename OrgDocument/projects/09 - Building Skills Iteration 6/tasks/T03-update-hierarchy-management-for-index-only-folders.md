# T03 - Update hierarchy-management for Index-Only Folders

**Task ID**: T03
**Phase**: Phase 2 - Skills
**Priority**: P0
**Estimated Effort**: 3.5 person-days (PERT 2/3/6, confidence 71%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: development
**Created**: 2026-12-11
**Last Updated**: 2026-12-11  
**Started**: 2026-12-11  
**Completed**: 2026-12-11

## Description

Make hierarchy-management create and recognise index-only folders: decomposition creates NN sub-model folders, build_metadata.py recognises exactly-two-digit folders, main.md files start with the model's number and name, and the number-to-name index is generated on build/refresh. Update its SKILL.md, references and tests.

## Detailed Requirements

- **Requirements**: R-007, R-011, R-012, R-015, R-010, R-018 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-003, SC-007 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] Decomposing a control participant creates a folder named with the next 2-digit index, whose main.md starts with the number and name — *Done when: Unit test on a fixture*
- [x] build_metadata.py builds the same nodes from an index-only tree as from the equivalent old-named tree — *Done when: Unit test comparing both fixtures*
- [x] Build/refresh writes the number-to-name index in the place and format T02 defines — *Done when: Unit test*
- [x] SKILL.md, references and gate describe only the new naming — *Done when: No remaining NN-NameBoundary pattern except where older trees are described*
- [x] Decomposition has no depth limit: a sub-model can be created at any level — *Done when: No depth check in hierarchy-management scripts or SKILL.md*

## Deliverables

- Updated hierarchy-management skill and tests

## Dependencies

- T02 - Specify the Index-Only Naming Convention

## Risks

- Old-named trees stop building before they are converted — *Mitigation: Have build_metadata.py report an old-named folder with a pointer to migration-tools instead of silently skipping it*

## Outcome

`hierarchy-management` 2.0.0 follows the index-only convention:

- **`build_metadata.py`**
  - **Folder recognition:** it reads a folder as a sub-model only if the folder's name is exactly two digits; other folders, such as `test-cases`, are ignored.
  - **Old names:** a folder with an old-style name gives `OLD-NAMING`. The tool lists the folders and writes nothing; `--index` also refuses to write.
  - **Participant matching:** a sub-model is matched to its participant only through the `%% Decomposition:` comment, `folder-creation.log`, or the stored `folder`. The fallback through the folder name is gone (G-2).
  - **Process name:** a new process's name and id come from its `main.md` heading. With no heading, the build fails (G-1).
  - **Indexes:** it writes the per-process `hierarchy-index.md` on every build. `--index` also writes the whole-tree `orgModel/hierarchy-index.md` (DD-004, G-4). `--check` covers both.
  - **Depth:** there is no depth limit. A 12-level tree builds without a depth warning (R-018).
- **Documentation and gate**
  - **SKILL.md:** the steps now give the folder as `[NN]`, the heading as `# [NN] - [Participant Label] Boundary`, and make the `%% Decomposition:` comment required. They state that there is no depth limit.
  - **New reference** `references/folder-naming.md`.
  - **Updated references:** `stub-files.md` (heading, `BND-[path]-[ParticipantId]` boundary id, Hierarchy Path; G-3 for new boundaries), `navigation.md`, `build-refresh.md`, `hierarchy-metadata-schema.md`, `decomposition-patterns.md` and `scale-management.md`.
  - **gate.json 1.1.0:** folder pattern `[0-9][0-9]/`; `hierarchy-index.md` is now required; links must take the form `[NN - Name](NN/main.md)`.
- **Tests**
  - The builder tests (33) use index-only fixtures, plus new tests for: old naming, name sources, matching without the folder name, both indexes, and depth.
  - The builder fixtures in `hierarchy-validation` and `org-model-map` were also moved to the new names (these were planned for T04).
  - All skill unit tests pass, and the integration suite passes 99/99. The gate passes on an index-only sample tree.
- **Real orgModel until T07:** its processes still have old names. `RealOrgModelTest` now checks that they are reported for conversion and not built. The existing metadata, the index files and the map data are untouched.
