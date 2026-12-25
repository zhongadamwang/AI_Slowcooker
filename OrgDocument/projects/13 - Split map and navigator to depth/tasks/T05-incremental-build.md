# T05 - Build only the pages whose inputs changed

**Task ID**: T05  
**Phase**: Phase 2 - Per-Level Data and Build  
**Priority**: P0-Critical  
**Estimated Effort**: 2.75 person-days (PERT; calibrated 0.8–1.6 h)  
**Status**: Not Started  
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

- [ ] After a change to one leaf model, only its two pages are rewritten
- [ ] Renaming a model rewrites its pages, its parent's and its descendants'
- [ ] A second run with no change writes nothing
- [ ] Nothing is written under the orgModel

## From the Design (T01)

- Owner's decision D-1: the build command lives in the new skill `edps-model-navigation`, which calls the map and navigator skills' per-level builders. The skill itself (catalogue S44, SKILL.md, gate) was created in T04, with the shared files.
- Names come from `shared/model-index.js`, so a rename rewrites the index and the renamed model's data, not its descendants' pages; the fingerprint is the first line of each `level-data.js` ([design §8](../artifacts/Design/per-level-design.md#8-fingerprint-and-the-build)).

- From T02: parse only the processes whose levels' fingerprints changed (and the organization level when the index or the organization's domain model changed), so a build does not read the whole orgModel.

## Dependencies

- T02 (Build map data for one level)
- T03 (Build scene data for one level)
- T04 (Write the shared files once)
