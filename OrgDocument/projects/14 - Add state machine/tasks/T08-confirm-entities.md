# T08 - Confirm which of this organization's entities need a lifecycle

**Task ID**: T08  
**Phase**: Phase 4 - This Organization's Lifecycles  
**Priority**: P0-Critical  
**Estimated Effort**: 0.62 person-days (PERT; calibrated 0.2–0.4 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-26

## Description

Run the list over this orgModel and confirm it with the owner.

## Objectives

- An agreed list for this organization

## Detailed Requirements

Covers R-004, R-016 (goals SC-001, SC-003).

- **FR-08.1**: Present each listed entity with its reason; the owner confirms or rules out
- **FR-08.2**: Record the decisions in the orgModel as designed

## Acceptance Criteria

- [x] The owner confirms the list: "Yes" to the recommendation ([entity-decisions.md](../artifacts/Source%20Materials/entity-decisions.md))
- [x] The check reports no entity without a decision: the five ruled out are recorded; the six confirmed are reported (LC-8) until T09 adds their lifecycles

## Work Done (2026-12-26)

- `Without a lifecycle` tables added to the homes of the five ruled out: the organization's domain model (HierarchyMetadata, OrgModel), 01/08 (ProjectState, SkillRegistry) and 02 (FeedbackItem). 02's domain model has no Entities section, so its Lifecycles section goes after Core Entities.
- `check_lifecycles.py --needs`: 11 listed, 5 without a lifecycle, 6 without a decision yet (ChangeRecord, GitHubIssue, ModelFolder, ProcessNode, ProjectRecord, TaskFile), for T09.
- Nothing else that reads the domain models changed: the hierarchy checks of 01, 02 and 03 report the same findings as before (8 HE-3 warnings in 01, which predate this project). Rebuilding Model navigation rewrote the level data of 01/08 and 02, whose navigator Domain model tab shows the domain model's text.

## Dependencies

- T04 (Find the entities that need a lifecycle)
