# T11 - Build this organization's pages and retire the root pages

**Task ID**: T11  
**Phase**: Phase 4 - Integration  
**Priority**: P1-High  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.3–0.6 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

Build OrgDocument/Model navigation for this organization, remove the two pages from the orgModel root, and update the live references to them.

## Objectives

- The orgModel holds only model data

## Detailed Requirements

Covers R-004, R-005, R-018, R-028, R-029 (goals SC-001, SC-005).

- **FR-11.1**: Model navigation built for orgModel 01, 02 and 03
- **FR-11.2**: orgModel/org-model-map.html and process-navigator.html removed
- **FR-11.3**: Live references updated: orgModel 03 main.md, the OrgModelMapPage entry in the organization domain model, tc-maint-003, tc-map-001, and the skills' default paths

## Acceptance Criteria

- [x] Every model folder has its two pages in Model navigation (15 levels, 56 files, 880 KB)
- [x] No page is left in the orgModel (it holds the models, the index, the organization's domain model and its figure set)
- [x] No live reference points to the old pages; closed projects' records are left as they are

## Result

- `OrgDocument/Model navigation` built by `build_navigation.py`: 15 levels, each with `org-model-map.html`, `process-navigator.html` and `level-data.js`, plus `shared/` and `build-state.json`; a second build writes nothing
- `OrgDocument/orgModel/org-model-map.html` and `process-navigator.html` removed
- Live references updated: orgModel 03 `main.md` (The Current Map), the `OrgModelMapPage` row of the organization's `domain-model.md`, test cases `tc-maint-003` and `tc-map-001`; the collaboration diagrams' "`org-model-map.html` page" stays true (each level's page has that name)
- Every Browse link (36, from the 14 model folders and the index) resolves
- Skills: `build_navigator_page.py` no longer writes into the orgModel by default (`--out` is required, like the map's); the navigator's quick start builds the per-level pages; `build_navigation.py` prints the data builders' warnings
- The `edps-model-navigation` gate passes on this project; run_suite.py 123 of 123

## Dependencies

- T05 (Build only the pages whose inputs changed)
- T06 (Map page for one level)
- T07 (Navigator page for one level)
- T08 (Organization-level pages at the root)
