# T07 - Navigator page for one level

**Task ID**: T07  
**Phase**: Phase 3 - The Pages  
**Priority**: P0-Critical  
**Estimated Effort**: 2.75 person-days (PERT; calibrated 0.8–1.6 h)  
**Status**: Complete  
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

- [x] Each level's navigator opens from file:// and plays only that level
- [x] Step inside, then back, lands on the step left, both with the page's Back and the browser's (driven over the DevTools protocol like a user)
- [x] The navigator's existing tests are carried over or replaced (the single page is unchanged; all its tests pass)

## Result

- `navigator-page.js` has a level mode beside the single page: `NavigatorPage.startLevel(ModelNavigation, figures, document, {repo_base})` plays the level's scene from its `level-data.js`; the other levels are stub scenes from the model index (name and parent, nothing to play)
- Stepping inside writes the step and choices into the page's address (`#at=…&c=…`) and opens the child's page with `#from=<parent>@<step>`; ↑ Back to parent goes back in the browser's history when the page was opened from its parent, else opens the parent's page; the address restores the step left (`#at`) and a tab (`#tab`)
- The breadcrumb's levels, the Sub-processes tab and document links open other levels' pages; the process picker is hidden; the map link opens the level's map
- The organization level offers the processes as cards, each opening its navigator
- `build_navigator_page.level_shell(folder, context)` and `LEVEL_PAGE`; the build passes each shell the repository root relative to its folder, for links to model files
- Tests: 6 browser tests and one driven over the DevTools protocol (step inside, browser back, Up, Up from a page opened directly), 2 shell tests; run_suite.py 122 of 122

## Dependencies

- T03 (Build scene data for one level)
- T04 (Write the shared files once)
