# T06 - Map page for one level

**Task ID**: T06  
**Phase**: Phase 3 - The Pages  
**Priority**: P0-Critical  
**Estimated Effort**: 3.33 person-days (PERT; calibrated 1.0–2.0 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

The map page shows one level: the model in full, sub-models as boxes that open their own map, a link up, the breadcrumb trail, entity cards that link to a class's home, and the link to the same level's navigator.

## Objectives

- A map per level that leads up and down

## Detailed Requirements

Covers R-008, R-009, R-013, R-015, R-016, R-023, R-027 (goals SC-001, SC-002, SC-006).

- **FR-06.1**: Draw the level from its level data with the existing scene layout
- **FR-06.2**: Child boxes and the parent link open the other levels' map pages
- **FR-06.3**: Breadcrumb trail with every ancestor as a link
- **FR-06.4**: Cross-level entities shown with properties and a link to their home
- **FR-06.5**: Link to the same level's navigator

## Acceptance Criteria

- [ ] Each level's map opens from file:// and shows only that level
- [ ] Every child box, parent link and breadcrumb opens the right page
- [ ] An entity from another level shows its properties and opens its home
- [ ] The map's existing tests are carried over or replaced

## From the Design (T01)

- Sibling rings stay (owner's decision D-3), named from the shared model index.
- The tree panel stays, showing only the path down to this level; the level tabs go.
- An entity defined at another level is marked on the map and its card links to its home; its properties load from the home's data.

## Dependencies

- T02 (Build map data for one level)
- T04 (Write the shared files once)
