# T08 - Model 03 as Org Model Maintenance and Viewing

**Task ID**: T08  
**Phase**: Phase 3 - Models 02 and 03  
**Priority**: P0  
**Estimated Effort**: 2.67 person-days (PERT 1.5/2.5/4.5, confidence 72%)  
**Status**: Completed  
**Assigned**: Unassigned  
**Category**: development  
**Created**: 2026-12-13  
**Last Updated**: 2026-12-13  
**Started**: 2026-12-13  
**Completed**: 2026-12-13

## Description

Rename model 03 from Network Diagram Graph Process to Org Model Maintenance and Viewing, and model the update-then-map cycle: updating the orgModel after a project, refreshing hierarchy metadata and the index, and viewing the result in the org model map. Give it the full per-folder content at one level, unless the depth rule calls for children. Update links and names that refer to the old name.

## Detailed Requirements

- **Requirements**: R-012, R-013, R-020, R-021, R-022, R-023, R-024, R-025, R-026, R-027, R-028, R-029, R-030, R-031, R-032, R-033, R-034 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-003, SC-004 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] Model 03 carries the new name in its main.md heading and in the hierarchy index — *Done when: hierarchy-index.md and hierarchy-index.json show Org Model Maintenance and Viewing for 03*
- [x] Model 03's diagrams show the update, refresh and map-viewing steps — *Done when: process.md steps and collaboration.md participants cover orgmodel-update, the metadata refresh and the org model map*
- [x] Model 03 meets the per-folder definition of done — *Done when: Each R-021 to R-034 item checked and recorded*
- [x] No link or project record still uses the old name for model 03 — *Done when: A search for Network Diagram Graph Process finds only historical entries*

## Deliverables

- orgModel/03 model files

## Dependencies

- T02 - Design the Target Model Structure

## Risks

- PRJ-08 records refer to the old name — *Mitigation: Update PRJ-08's link text only; leave its history entries*

## Result

- **Renamed.** Model 03 is now "Org Model Maintenance and Viewing" in its main.md heading. Its old `hierarchy-metadata.json` was removed and rebuilt, so `hierarchy-index.md` and `.json` show the new name for 03.
- **Modeled at one level.** The diagram shows the update-then-map cycle: Org Model Update (`orgmodel-update`), Metadata Refresh (`build_metadata.py --index`) and Map Build (`org-model-map`), with Developer, AI Assistant and five entities (Project Analysis, Org Model, Hierarchy Metadata, Hierarchy Index, Org Model Map Page). Three controls, each one skill, so no children (R-020, DD-005). process.md has four steps, each with its skill and test case.
- **Definition of done (R-021 to R-034).** Every participant in the vocabulary; every entity has a same-named class (OrgModel, HierarchyMetadata and OrgModelMapPage as summaries pointing to model 01, DD-006); 4 business rules; test cases tc-maint-001 to 004, each traced to a step; no placeholder left.
- **Old name.** PRJ-08's main.md and README and the `projects.md` registry use the new name, noting the old one. Other mentions are history (PRJ-08 analysis and testing, PRJ-09 reports, PRJ-08's saved map data) and stay.
- **Checks.** Metadata schema valid; HX-6 and HN-5 pass; the map shows 15 models on 4 levels, 14 boundaries, 50 entities all with a class, 82 relationships, 0 warnings; no broken links in the orgModel, PRJ-10 or the edited PRJ-08 files; lint 43/43; suite 102/102.
