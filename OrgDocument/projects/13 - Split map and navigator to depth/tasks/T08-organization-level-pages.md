# T08 - Organization-level pages at the root

**Task ID**: T08  
**Phase**: Phase 3 - The Pages  
**Priority**: P1-High  
**Estimated Effort**: 1.67 person-days (PERT; calibrated 0.5–1.0 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

The map and navigator at the root of Model navigation show the organization: the top processes as boxes that link down, and the organization's master data.

## Objectives

- An entry point for the whole organization

## Detailed Requirements

Covers R-017, R-018 (goals SC-001, SC-002).

- **FR-08.1**: Root map: top processes and the organization's master data
- **FR-08.2**: Root navigator: the top processes to choose from, each opening its level
- **FR-08.3**: File names org-model-map.html and process-navigator.html

## Acceptance Criteria

- [x] Both root pages open from file:// and lead to every top process
- [x] Master data entities show their properties (on the organization map, and on every process level that uses them, loaded from the organization level)

## From the Design (T01)

- Today's map never draws the master data itself; the root map adds an "Organization master data" box with one entity per master-data class.

## Result

- Most of the work came with T02 (master data as entities of the organization level), T06 and T07 (level pages, the navigator's chooser); this task checked the real pages and filled the gaps
- The map renderer shares one row of regions by what each holds, so the master-data box is no longer squeezed into half the model (names were cut off); several rows keep equal cells; the single page's tests pass
- Bug found and fixed: the build's organization-wide hash did not cover the page scripts, the page templates or the figure set, so a change to them was never written; they are now inputs (a change rebuilds every level, writing only what changed), tested with a new figure set
- Tests: 2 browser tests (master data on the organization map with properties; a process level loading master-data properties from the organization level), 1 build test; run_suite.py 122 of 122

## Dependencies

- T06 (Map page for one level)
- T07 (Navigator page for one level)
