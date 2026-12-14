# T05 - Model the Change, Compliance and Orchestration Children

**Task ID**: T05  
**Phase**: Phase 2 - Model 01  
**Priority**: P0  
**Estimated Effort**: 3.67 person-days (PERT 2/3.5/6, confidence 68%)  
**Status**: Completed  
**Assigned**: Unassigned  
**Category**: development  
**Created**: 2026-12-13  
**Last Updated**: 2026-12-13  
**Started**: 2026-12-13  
**Completed**: 2026-12-13

## Description

Model three children of model 01: Process, Change and Model Integration; Compliance and Validation; and Orchestration and Meta. Each gets the full per-folder content, using the content T01 assigned to it.

## Detailed Requirements

- **Requirements**: R-021, R-022, R-023, R-024, R-025, R-026, R-027, R-028, R-029, R-030, R-031, R-032, R-033, R-034, R-046 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-004 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] Each of the three children meets the per-folder definition of done — *Done when: Each R-021 to R-034 item checked per folder and recorded*
- [x] Each child's diagram shows its catalogue skills as participants — *Done when: Diagrams checked against .github/skills/README.md*
- [x] Each child has at least one test case for each of its process steps — *Done when: test-case-list.md entries with files in test-cases/*

## Deliverables

- Three child model folders under orgModel/01

## Dependencies

- T03 - Rebuild Model 01's Top Level

## Risks

- Overlap with model 03 (orgmodel-update, hierarchy refresh) — *Mitigation: Model 01 shows the skills; model 03 shows the maintenance cycle and refers to them*

## Result

Three children written in full: [06 Process, Change and Model Integration](../../../orgModel/01/06/main.md), [07 Compliance and Validation](../../../orgModel/01/07/main.md) and [08 Orchestration and Meta](../../../orgModel/01/08/main.md). Every child of model 01 is now written; no stub files remain.

- **Depth rule**: 6, 3 and 3 single-skill controls; none is decomposed.
- **Carried content**: change management (process flowchart rewritten without learning paths, tc-impact-001 to 003, RiskLevel) in 06; compliance and hierarchy validation (diagram 10, tc-compliance-001 to 006, tc-hv-001 to 004, ComplianceGroup, ValidationGroup) in 07; the skill navigator (diagram 4, Skill Registry and Project Context, now classes SkillRegistry and ProjectState) in 08. The missing skills are added: process-merge, process-findtopandupdate, model-integration and orgmodel-update in 06; integration-testing in 07; edps-workflow-orchestrator in 08.
- **F-6**: 07 calls the boundary rules and reads their results; 05/01 owns the rules and their tc-bv cases.
- **Participants**: roles, skills and systems only, no named people (R-046).
- **Test cases**: 23 in the three folders (13 carried, 10 new), at least one per step.

**Per-folder definition of done** (06 to 08): R-021 to R-027 and R-029 to R-033 met; R-028 not applicable; R-034 met. Vocabulary checked by script. All `software`.

**Checks**: metadata valid; HX-6 and HN-5 pass; org model map 15 models on 4 levels, 13 boundaries, 45 entities all with a class, 78 relationships, 0 warnings; link check 0 broken; lint 43/43; suite 102/102.
