# T04 - Write the shared files once

**Task ID**: T04  
**Phase**: Phase 2 - Per-Level Data and Build  
**Priority**: P0-Critical  
**Estimated Effort**: 1.17 person-days (PERT; calibrated 0.4–0.7 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

Write the page scripts, the organization's master data and the class catalogue once at the root of Model navigation, and let pages use the figure set and settings from the orgModel.

## Objectives

- Pages carry only their own level's data

## Detailed Requirements

Covers R-019, R-020, R-030 (goals SC-005).

- **FR-04.1**: Shared scripts and data written as files a page loads with a relative script reference
- **FR-04.2**: Shared files rewritten only when their content changes
- **FR-04.3**: The figure set and settings are read from the orgModel, never copied into it or written there

## Acceptance Criteria

- [x] A page opened from file:// loads the shared files and works offline (browser test: a page two levels deep loads every shared script and the model index)
- [x] Rebuilding with unchanged inputs leaves the shared files untouched
- [x] Nothing is written under the orgModel (writing there is refused; tested)

## From the Design (T01)

- The figure set is copied into `shared/` (owner's decision D-2); nothing outside Model navigation is referenced.

## Result

- New skill `edps-model-navigation` 0.1.0, catalogued as S44 (Visualization; orchestrator 2.2.0), with SKILL.md, gate.json (lint clean), INDEX and README rows. Created here rather than in T05, because the shared files belong to it (decision D-1)
- `scripts/shared_files.py`: the page scripts of both skills, the figure set copied from the orgModel (neutral set when absent), and `model-index.js` (every model's folder, id, name, level, parent and children; [format](../../../../.github/skills/edps-model-navigation/references/model-index-format.md)); written only when changed, files no longer produced removed
- `test_shared_files.py`: 7 tests, one in a headless browser; run_suite.py 119 of 119
- The page CSS stays in the page templates for now; T06 and T07 decide whether it moves to `shared/`

## Dependencies

- T01 (Design the per-level pages and the Model navigation folder)
