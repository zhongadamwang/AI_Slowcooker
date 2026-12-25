# T11 - Build this organization's pages and retire the root pages

**Task ID**: T11  
**Phase**: Phase 4 - Integration  
**Priority**: P1-High  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.3–0.6 h)  
**Status**: Not Started  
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

- [ ] Every model folder has its two pages in Model navigation
- [ ] No page is left in the orgModel
- [ ] No live reference points to the old pages; closed projects' records are left as they are

## Dependencies

- T05 (Build only the pages whose inputs changed)
- T06 (Map page for one level)
- T07 (Navigator page for one level)
- T08 (Organization-level pages at the root)
