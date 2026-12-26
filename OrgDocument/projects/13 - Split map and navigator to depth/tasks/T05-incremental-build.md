# T05 - Build only the pages whose inputs changed

**Task ID**: T05  
**Phase**: Phase 2 - Per-Level Data and Build  
**Priority**: P0-Critical  
**Estimated Effort**: 2.75 person-days (PERT; calibrated 0.8–1.6 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

One build command walks the orgModel, works out each level's inputs, compares their fingerprint with the one recorded in the page, and rebuilds only the pages that changed.

## Objectives

- A small change rebuilds little

## Detailed Requirements

Covers R-002, R-004, R-005, R-024, R-025, R-028, R-029 (goals SC-001, SC-004, SC-005).

- **FR-05.1**: Each page records the fingerprint of its inputs
- **FR-05.2**: Pages whose fingerprint matches are left untouched
- **FR-05.3**: Pages of removed models are removed; new models get pages
- **FR-05.4**: Named model folders can be rebuilt by hand
- **FR-05.5**: The command reports which pages it wrote

## Acceptance Criteria

- [x] After a change to one leaf model, only its two pages are rewritten: only that level's `level-data.js` (the page files are static shells that change only with the skills; T06 and T07 add them)
- [x] Renaming a model rewrites its pages, its parent's and its descendants': better than planned, it rewrites only the model index and that level's data; the levels below keep their files (names come from the shared index)
- [x] A second run with no change writes nothing (and reads no process)
- [x] Nothing is written under the orgModel (refused; tested)

## From the Design (T01)

- Owner's decision D-1: the build command lives in the new skill `edps-model-navigation`, which calls the map and navigator skills' per-level builders. The skill itself (catalogue S44, SKILL.md, gate) was created in T04, with the shared files.
- Names come from `shared/model-index.js`, so a rename rewrites the index and the renamed model's data, not its descendants' pages; the fingerprint is the first line of each `level-data.js` ([design §8](../artifacts/Design/per-level-design.md#8-fingerprint-and-the-build)).

- From T02: parse only the processes whose levels' fingerprints changed (and the organization level when the index or the organization's domain model changed), so a build does not read the whole orgModel.

## Result

- `edps-model-navigation/scripts/build_navigation.py` (skill 0.2.0): one command builds every level's `level-data.js` (map and scene data), the shared files and `build-state.json`; `--refresh`, `--folder` (hand rebuild), `--quiet`; reports every file written and removed
- Two tiers, refining the design ([§8](../artifacts/Design/per-level-design.md#refined-in-t05-where-the-fingerprints-live)): a hash per process decides which processes are read (unchanged ones are not parsed, which also covers the criterion moved from T02 and T03); each level is written only when its data text changed, which cannot miss an input
- Both data builders take `only=` (a set of process folders)
- `test_build_navigation.py`: 10 tests (first build, no-change run, leaf change, change at a class home, rename, removal, hand rebuild, organization change, never inside the orgModel, command output); run_suite.py 120 of 120
- This orgModel: 25 files, 0.08 s; a second run reads and writes nothing; level 01/05's data is 31 KB
- Page files: the build writes each level's page shells through a hook the page skills fill in T06 and T07

## Dependencies

- T02 (Build map data for one level)
- T03 (Build scene data for one level)
- T04 (Write the shared files once)
