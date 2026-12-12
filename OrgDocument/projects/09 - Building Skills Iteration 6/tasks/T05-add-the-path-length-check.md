# T05 - Add the Path-Length Check

**Task ID**: T05
**Phase**: Phase 2 - Skills
**Priority**: P1
**Estimated Effort**: 1.0 person-days (PERT 0.5/1/1.5, confidence 92%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: development
**Created**: 2026-12-11
**Last Updated**: 2026-12-11

## Description

Add a check (in hierarchy-validation) that reports any model path that would exceed the Windows limit with a clone path of up to 100 characters, and a test that a tree 10 sub-model levels deep passes it.

## Detailed Requirements

- **Requirements**: R-001, R-016, R-018 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-005 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] A 10-level index-only fixture passes the check with a 100-character clone path assumed — *Done when: Unit test*
- [ ] The check never fails or warns about a tree because of its depth alone; a tree deeper than 10 levels whose paths fit passes — *Done when: Unit test with a 12-level fixture*
- [ ] A path that would exceed 260 characters is reported with its length and the folder to shorten — *Done when: Unit test with an over-long fixture*

## Deliverables

- Path-length rule and tests in hierarchy-validation

## Dependencies

- T02 - Specify the Index-Only Naming Convention

## Risks

- Long file names (not folders) push a path over the limit — *Mitigation: Measure against the longest file name the skills write, not just folder depth*
