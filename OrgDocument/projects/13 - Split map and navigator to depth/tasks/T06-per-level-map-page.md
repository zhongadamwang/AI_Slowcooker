# T06 - Map page for one level

**Task ID**: T06  
**Phase**: Phase 3 - The Pages  
**Priority**: P0-Critical  
**Estimated Effort**: 3.33 person-days (PERT; calibrated 1.0–2.0 h)  
**Status**: Complete  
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

- [x] Each level's map opens from file:// and shows only that level
- [x] Every child box, parent link and breadcrumb opens the right page
- [x] An entity from another level shows its properties and opens its home (loaded from the home's level-data.js on demand)
- [x] The map's existing tests are carried over or replaced (the single page is unchanged; all its tests pass)

## From the Design (T01)

- Sibling rings stay (owner's decision D-3), named from the shared model index.
- The tree panel stays, showing only the path down to this level; the level tabs go.
- An entity defined at another level is marked on the map and its card links to its home; its properties load from the home's data.

## Result

- `map-page.js` has a level mode beside the single page: a page whose `<body>` names its level draws that level from its `level-data.js` and the shared model index; another model (ring, sub-model icon, tree row) opens that level's map; Esc goes up; the header shows the breadcrumb (every level a link), Up and the level's navigator; the level tabs are hidden and the tree shows the path down to the level
- An entity defined at another level is drawn with a dashed outline; its card names its home with a link and loads its properties from the home's data
- `MapScene.levelDocument(level, index)` rebuilds the shape the renderer draws, so the layout code is unchanged; other models are stubs drawn as rings (parent, siblings, far levels)
- `build_map_page.level_shell(folder)` and `LEVEL_PAGE`: the page template with scripts from `shared/` and the data beside it; the build writes it into every level
- New shared script `edps-model-navigation/assets/model-navigation.js`: links between levels, the breadcrumb, loading another level's data
- Level data gains `model.child_boundaries` and `class_homes` (ghost chips name their home)
- Tests: `test_map_level_page.py` (8), `test_level_pages.py` (7: links, header, dashed entity, card loading from the home, ring and sub-model clicks open those maps, organization level, helper); run_suite.py 122 of 122

## Dependencies

- T02 (Build map data for one level)
- T04 (Write the shared files once)
