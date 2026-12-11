# T08 - End-to-End Validation

**Task ID**: T08
**Phase**: Phase 4 - Validation & Release
**Priority**: P0
**Estimated Effort**: 1.67 person-days (PERT 1/1.5/3, confidence 84%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: testing
**Created**: 2026-12-11
**Last Updated**: 2026-12-11

## Description

Check every success criterion on the converted repository: naming, no information loss, all skills working (unit tests, integration suite, gates on existing projects), the 10-level path check, the reading aids, and PRJ-08's map pages rebuilt from the converted orgModel.

## Detailed Requirements

- **Requirements**: R-001, R-003, R-006, R-007, R-009, R-015, R-016 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-002, SC-003, SC-005, SC-007 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] SC-001 to SC-007 each have a recorded pass or fail with evidence — *Done when: validation-report.md in artifacts/Testing*
- [ ] The integration suite passes and the gates of existing projects give the same results as before the change — *Done when: Before and after results recorded*
- [ ] PRJ-08's map pages rebuilt from the converted orgModel show the same models, entities and lines as before — *Done when: Counts compared*

## Deliverables

- artifacts/Testing/validation-report.md

## Dependencies

- T05 - Add the Path-Length Check
- T07 - Convert OrgDocument to the New Naming

## Risks

- A failure late in the project forces rework in several skills — *Mitigation: Run the suite at the end of T03, T04 and T06, not only here*
