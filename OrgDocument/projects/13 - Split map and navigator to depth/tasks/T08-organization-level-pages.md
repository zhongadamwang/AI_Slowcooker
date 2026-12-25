# T08 - Organization-level pages at the root

**Task ID**: T08  
**Phase**: Phase 3 - The Pages  
**Priority**: P1-High  
**Estimated Effort**: 1.67 person-days (PERT; calibrated 0.5–1.0 h)  
**Status**: Not Started  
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

- [ ] Both root pages open from file:// and lead to every top process
- [ ] Master data entities show their properties

## From the Design (T01)

- Today's map never draws the master data itself; the root map adds an "Organization master data" box with one entity per master-data class.

## Dependencies

- T06 (Map page for one level)
- T07 (Navigator page for one level)
