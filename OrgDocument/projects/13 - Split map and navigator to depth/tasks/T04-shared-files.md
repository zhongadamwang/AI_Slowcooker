# T04 - Write the shared files once

**Task ID**: T04  
**Phase**: Phase 2 - Per-Level Data and Build  
**Priority**: P0-Critical  
**Estimated Effort**: 1.17 person-days (PERT; calibrated 0.4–0.7 h)  
**Status**: Not Started  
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

- [ ] A page opened from file:// loads the shared files and works offline
- [ ] Rebuilding with unchanged inputs leaves the shared files untouched
- [ ] Nothing is written under the orgModel

## From the Design (T01)

- The figure set is copied into `shared/` (owner's decision D-2); nothing outside Model navigation is referenced.

## Dependencies

- T01 (Design the per-level pages and the Model navigation folder)
