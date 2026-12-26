# T02 - Read and check lifecycles

**Task ID**: T02  
**Phase**: Phase 2 - The Lifecycle Skill  
**Priority**: P0-Critical  
**Estimated Effort**: 2.17 person-days (PERT; calibrated 0.7–1.3 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

Create the new skill with a reader for the Lifecycles section of a domain-model.md and the structural checks.

## Objectives

- A checker any orgModel can run

## Detailed Requirements

Covers R-003, R-007, R-018, R-020, R-021 (goals SC-002, SC-005).

- **FR-02.1**: New skill folder with SKILL.md, scripts and tests; organization-generic
- **FR-02.2**: Read each stateDiagram-v2 block of a Lifecycles section into states and transitions with their labels
- **FR-02.3**: Structural checks: valid syntax, one initial state, every state reachable from it, a lifecycle only for a class defined in that file
- **FR-02.4**: Report as text and JSON with check codes; exit codes for errors

## Acceptance Criteria

- [ ] Fixtures for each check pass and fail as designed
- [ ] The checker runs over the whole orgModel in under a second
- [ ] No mention of this project in the skill

## Dependencies

- T01 (Design the lifecycle notation and the checks)
