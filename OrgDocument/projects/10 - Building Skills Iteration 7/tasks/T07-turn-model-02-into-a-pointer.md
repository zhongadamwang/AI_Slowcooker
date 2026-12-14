# T07 - Turn Model 02 into a Pointer

**Task ID**: T07  
**Phase**: Phase 3 - Models 02 and 03  
**Priority**: P1  
**Estimated Effort**: 1.12 person-days (PERT 0.75/1/2, confidence 70%)  
**Status**: Completed  
**Assigned**: Unassigned  
**Category**: integration  
**Created**: 2026-12-13  
**Last Updated**: 2026-12-13  
**Started**: 2026-12-13  
**Completed**: 2026-12-13

## Description

Replace model 02's content with a short pointer to the Design and Visualization child of model 01, keeping folder number 02. Update the links listed in T01 that should now point to the new place, and record which still point at 02.

## Detailed Requirements

- **Requirements**: R-006, R-011, R-003, R-004 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-002, SC-006 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] Model 02's main.md points to the Design and Visualization child and says why — *Done when: No placeholder diagrams remain in orgModel/02; the hierarchy index still lists 02*
- [x] Every link from T01's list into model 02 resolves, and those that should move are updated — *Done when: A link check over OrgDocument/orgModel and every link into model 02 finds no broken links (narrowed by the owner, DD-007)*

## Deliverables

- orgModel/02 pointer
- Updated links

## Dependencies

- T06 - Model the Design and Visualization Child

## Risks

- Skills expect full model files in every model folder — *Mitigation: Check build_metadata and hierarchy-validation on the pointer early; raise a change if a skill blocks it*

## Result

- **Model 02 is a pointer.** Its main.md says where the process is now modeled (01/05/03 and 01/05/02) and why the folder remains (DD-001). process.md, collaboration.md, test-case-list.md and test-cases/main.md are one-line pointers; no placeholder diagram remains. domain-model.md and vocabulary.md are unchanged.
- **The tools accept it.** `build_metadata.py --index` runs with no error, and the placeholder warning for 02 is gone; the hierarchy index still lists 02; metadata schema valid; HX-6 and HN-5 pass; the map still builds with 0 warnings.
- **Links from T01's list**: PRJ-06's main.md and README.md keep their link to 02 and now also name 01/05/03; PRJ-06's project-metadata.json gets a `linked_orgmodel_note`. The three skills and PRJ-07's implementation analysis still point at `02/domain-model.md`, which stays (F-1, DD-001). PRJ-06, PRJ-08 and PRJ-09 history files are kept as they are. PRJ-08's saved `org-model-map-data.json` is dated test evidence and is not rebuilt.
- **Link check**: every link in `OrgDocument/orgModel` and every link into model 02 resolves. A check over the whole of `OrgDocument` finds **146 broken links, the same 146 as before T07**: none was added, none is in the orgModel, and none points into model 02. They are in older project records: PRJ-08 sample data copied from another repository (58), PRJ-03 (34), PRJ-07 (16), PRJ-01 (15), `instructions.md` (14) and 9 others.

**Criterion narrowed**: the owner narrowed the second criterion to the orgModel and links into model 02 on 2026-12-13 ([DD-007](../artifacts/Analysis/design-decisions.md)); that check passes. The 146 older links are left as they are.

**Checks**: lint 43/43; suite 102/102.
