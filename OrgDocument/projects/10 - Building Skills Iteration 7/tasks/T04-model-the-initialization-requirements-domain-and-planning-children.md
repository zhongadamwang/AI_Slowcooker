# T04 - Model the Initialization, Requirements, Domain and Planning Children

**Task ID**: T04  
**Phase**: Phase 2 - Model 01  
**Priority**: P0  
**Estimated Effort**: 5.33 person-days (PERT 3/5/9, confidence 68%)  
**Status**: Completed  
**Assigned**: Unassigned  
**Category**: development  
**Created**: 2026-12-13  
**Last Updated**: 2026-12-13  
**Started**: 2026-12-13  
**Completed**: 2026-12-13

## Description

Model four children of model 01: Project Initialization and Tracking (with the GitHub issue skills), Requirements Processing, Domain Analysis, and Planning. Each gets the full per-folder content, using the content T01 assigned to it.

## Detailed Requirements

- **Requirements**: R-021, R-022, R-023, R-024, R-025, R-026, R-027, R-028, R-029, R-030, R-031, R-032, R-033, R-034, R-046 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-004 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] Each of the four children meets the per-folder definition of done — *Done when: Each R-021 to R-034 item checked per folder and recorded*
- [x] Each child's diagram shows its catalogue skills as participants, with GitHub as an external-system boundary where it appears — *Done when: Diagrams checked against .github/skills/README.md*
- [x] Each child has at least one test case for each of its process steps — *Done when: test-case-list.md entries with files in test-cases/*

## Deliverables

- Four child model folders under orgModel/01

## Dependencies

- T03 - Rebuild Model 01's Top Level

## Risks

- Children duplicate each other's steps — *Mitigation: Each step belongs to one child; the others reference it*

## Result

Four children written in full: [01 Project Initialization and Tracking](../../../orgModel/01/01/main.md), [02 Requirements Processing](../../../orgModel/01/02/main.md), [03 Domain Analysis](../../../orgModel/01/03/main.md) and [04 Planning](../../../orgModel/01/04/main.md).

- **Depth rule**: 5, 6, 3 and 3 single-skill controls; none is decomposed (recorded in each main.md and diagram).
- **Carried content**: model 01's GitHub workflow (diagram 7, tc-github-001 to 006, SyncDirection) in 01, with GitHub as an external-system box reached through its REST API (D-5); requirements merging and incremental requirements (diagram 6, tc-merge-001 to 004, the Requirement Source actor) in 02. 03 and 04 had no content before and are written from the skills.
- **Classes**: artifacts only (DD-002); model 01's GitHubIntegration, ProjectManagementSkill and RequirementsMerger skill classes are replaced by TaskFile, StatusReport, GitHubIssue, SourceMaterial, Requirement and the other artifact classes.
- **Test cases**: 25 in the four folders (10 carried, 15 new), at least one per step.

**Per-folder definition of done** (01 to 04): R-021 to R-027 and R-029 to R-033 met in each; R-028 not applicable; R-034 met. Vocabulary checked by script. R-019: all `software`.

**Checks**: metadata valid; HX-6 and HN-5 pass; org model map 15 models on 4 levels, 10 boundaries, 35 entities all with a class, 58 relationships, 0 warnings; link check 0 broken; lint 43/43. **Suite 101/102**: `test_cards_use_words` rejects the name "GitHub Issue" as if it were a raw class name; recorded as an addendum to [SKILL-CHG-001](../artifacts/Changes/2026-12-13-SKILL-CHG-001-map-tests-tied-to-old-model-01.md); the owner approved the one-line fix, and the suite passes 102/102.
