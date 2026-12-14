# T03 - Rebuild Model 01's Top Level

**Task ID**: T03  
**Phase**: Phase 2 - Model 01  
**Priority**: P0  
**Estimated Effort**: 2.83 person-days (PERT 2/2.5/5, confidence 70%)  
**Status**: Completed  
**Assigned**: Unassigned  
**Category**: development  
**Created**: 2026-12-13  
**Last Updated**: 2026-12-13  
**Started**: 2026-12-13  
**Completed**: 2026-12-13

## Description

Rewrite model 01 as the EDPS Skill Development Process: remove the people-training content, write its main.md, process.md, collaboration.md (the T02 top diagram), domain-model.md, vocabulary.md and test cases for the top level, then decompose the eight control participants with hierarchy-management and confirm each child's boundary_type.

## Detailed Requirements

- **Requirements**: R-007, R-008, R-014, R-015, R-019, R-021, R-022, R-023, R-024, R-025, R-026, R-027, R-028, R-029, R-030, R-031, R-032, R-033, R-034 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-004, SC-005 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] No people-training content remains in model 01 — *Done when: Every item on T01's removal list is gone; a search for Mentor, Learning Path and HR finds nothing in orgModel/01*
- [x] Model 01's top level meets the per-folder definition of done — *Done when: Each R-021 to R-034 item checked for orgModel/01 and recorded*
- [x] Model 01 has eight child folders, each with a %% Decomposition: comment in the parent diagram — *Done when: hierarchy-metadata.json lists eight decomposed children*
- [x] Each child's boundary_type is confirmed, not unknown — *Done when: Each child main.md's System Boundary section shows software or non-software*

## Deliverables

- orgModel/01 top-level files
- orgModel/01/01 to orgModel/01/08 child folders

## Dependencies

- T02 - Design the Target Model Structure

## Risks

- documentation-automation stubs overwrite hand-written content — *Mitigation: Follow orgmodel-update's EDPS-Hierarchy Guard; fill stubs, do not regenerate filled files*

## Result

Model 01 is now the EDPS Skill Development Process (id `edps-skill-development-process`; its metadata file was recreated so the new name is used). The people-training content is removed: a search of orgModel/01 for Mentor, Learning Path and HR finds nothing. The earlier content is in commit `7b36885`.

**Top level, per-folder definition of done:**

| Req | Check | Result |
|---|---|---|
| R-021 | main.md purpose, scope, stakeholders, requirement sources | Met |
| R-022 | Links to sub-models | Met: Sub-Processes table with 8 rows |
| R-023 | Activity diagram of the real steps | Met: 8 steps, 3 decisions |
| R-024 | Description of each step | Met |
| R-025 | One main collaboration diagram | Met |
| R-026 | Every participant typed | Met: 2 actors, 1 boundary, 8 controls, 7 entities |
| R-027 | Each control decomposed or marked | Met: 8 `%% Decomposition:` comments; metadata shows 8 decomposed |
| R-028 | Scenario diagrams use main-diagram participants | Not applicable: no scenario diagrams |
| R-029 | A class for each entity, same name | Met: map build reports 7 of 7 entities with a class, 0 warnings |
| R-030 | Class properties and relationships | Met |
| R-031 | classDef styling | Met |
| R-032 | Vocabulary defines every label and class | Met: checked by script |
| R-033 | A test case per step, listed and filed | Met: tc-iteration-001 to 008 |
| R-034 | Metadata refreshed, no invalid status | Met: `metadata_schema.py` valid; HX-6 and HN-5 pass |

**Children**: folders 01 to 08 created with hierarchy-management's stub files and `folder-creation.log`. Each child's `main.md` declares Boundary Type `software` (DD-006) and lists its skills; their process, collaboration and domain-model files are stubs for T04, T05 and T06 to fill.

Skill files still mention "Skill Development Process" and `orgModel/01/…` paths only as examples (`project-document-management`, `org-model-map` reference); changing skills is out of scope (R-042).

**Checks**: lint 43/43, link check 0 broken, S19 passed. The suite is 101/102: three tests in `org-model-map` read the real orgModel and break on the new model 01 (two are tied to the old names, one finds a 0.47 px layout overflow). Recorded as [SKILL-CHG-001](../artifacts/Changes/2026-12-13-SKILL-CHG-001-map-tests-tied-to-old-model-01.md); the owner chose option A, and after the fix the suite passes 102/102.
