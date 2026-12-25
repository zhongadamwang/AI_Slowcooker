# T21 - Move between levels and processes

**Task ID**: T21  
**Phase**: Phase 3 - The Page  
**Priority**: P0-Critical  
**Estimated Effort**: 2.75 person-days (PERT 1.5/2.5/5, confidence 84%)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-24  
**Last Updated**: 2026-12-24

## Description

Let the user open any process, step into a decomposed control to play its sub-scene, and step back to the parent at the step they left; a breadcrumb shows where they are. The organization's domain model's classes appear as the shared items they are.

## Objectives

- Every level of every process is reachable from the page

## Detailed Requirements

Covers R-011, R-012, R-019 (goals SC-001).

- **FR-21.1**: Process picker with every process in the data
- **FR-21.2**: Step into a decomposed control; back returns to the same step of the parent
- **FR-21.3**: Breadcrumb from the process to the current level
- **FR-21.4**: Organization master data items marked as shared

## Acceptance Criteria

- [x] From the process picker, every scene can be reached by stepping in
- [x] Stepping back returns to the parent at the step that was left

## Dependencies

- T18 (Render a scene on the stage)

## Completion Notes (2026-12-24)

**Actual effort**: about 30 minutes (estimate 2.75 person-days); the Step inside signs, Back to parent and the breadcrumb were already drawn in T17 and T18.

- `edps-process-navigator` 0.10.0, `assets/navigator-page.js`: stepping in through a sign remembers the step and choices of the scene left; Back to parent and the breadcrumb restore them; picking another process starts afresh. `reachable` lists the scenes reached by stepping in. Entities whose class is organization master data carry a **shared** tag, with "shared by the whole organization" in their text alternative and "(shared)" in the caption.
- Tests: reachability (page tests) and the shared tag (stage tests); 20 in those two files.
- Current orgModel: all 14 scenes are reached from the 3 processes by stepping in. In headless Chrome: at step 7 of 01, stepping into Domain Analysis and back returned to step 7 of 38 ("Write requirements and goals"); 01 › 01/05 › 01/05/02 and back through each breadcrumb returned to the step left; 6 entities in 01 are shared (Project Record, Requirements Set, Domain Concepts, Task Breakdown, Org Model, AI Agent Skill). `OrgDocument/orgModel/process-navigator.html` rebuilt.
- `run_suite.py`: 112 of 112.

