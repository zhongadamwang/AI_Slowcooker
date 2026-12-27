# T01 - Design the lifecycle notation and the checks

**Task ID**: T01  
**Phase**: Phase 1 - Design  
**Priority**: P0-Critical  
**Estimated Effort**: 1.62 person-days (PERT; calibrated 0.5–1.0 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

Decide the details the answers leave open and show them to the owner as a design note with worked lifecycles for two real entities.

## Objectives

- Agree one notation and one set of checks before the skill is written

## Detailed Requirements

Covers R-001, R-005, R-006, R-007, R-008, R-009, R-010, R-015, R-016, R-021 (goals SC-001, SC-002, SC-003).

- **FR-01.1**: The Lifecycles section: its place in domain-model.md, one stateDiagram-v2 block per entity, headings, and how a using level points to the home's lifecycle
- **FR-01.2**: How a transition names the message that causes it (label text and matching rule), and how a transition no message causes is written on purpose
- **FR-01.3**: How an entity confirmed to need no lifecycle is recorded, so it is not flagged again
- **FR-01.4**: The checks: well formed, one initial state, every state reachable, and the two message warnings; their codes and wording
- **FR-01.5**: Where the deliverable verbs come from (the Process Navigator's list and the organization's override)
- **FR-01.6**: The new skill's name and scripts, and what the existing skills must keep

## Acceptance Criteria

- [x] A design note in artifacts/Design covers each item above ([lifecycle-design.md](../artifacts/Design/lifecycle-design.md))
- [x] Worked lifecycles for TaskFile and ChangeRecord render on GitHub and pass the designed checks by hand (rendered with Mermaid 10.9.1: [worked-lifecycles.png](../artifacts/Design/worked-lifecycles.png))
- [x] The owner approves the design, including R-008 and R-021: "Yes, I approve the design" (2026-12-25)

## Dependencies

- None
