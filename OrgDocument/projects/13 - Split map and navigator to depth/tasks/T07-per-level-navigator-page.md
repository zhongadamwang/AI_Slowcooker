# T07 - Navigator page for one level

**Task ID**: T07  
**Phase**: Phase 3 - The Pages  
**Priority**: P0-Critical  
**Estimated Effort**: 2.75 person-days (PERT; calibrated 0.8–1.6 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

The navigator page plays one level's scene. Stepping inside a decomposed control opens the child level's page; Back, or the browser's back button, returns to the parent page at the step left. The page shows the breadcrumb trail, the model tabs and the link to the same level's map.

## Objectives

- A navigator per level that steps down and back

## Detailed Requirements

Covers R-010, R-011, R-012, R-014, R-015, R-021, R-022, R-023 (goals SC-002, SC-003).

- **FR-07.1**: Stepping inside opens the child page with the return step in the address
- **FR-07.2**: Back and the browser's back button return to the step left
- **FR-07.3**: Breadcrumb trail with every ancestor as a link
- **FR-07.4**: Tabs and the link to the same level's map keep working

## Acceptance Criteria

- [ ] Each level's navigator opens from file:// and plays only that level
- [ ] Step inside, then back, lands on the step left, both with the page's Back and the browser's
- [ ] The navigator's existing tests are carried over or replaced

## Dependencies

- T03 (Build scene data for one level)
- T04 (Write the shared files once)
