# T10 - Migrate the orgModel's rules

**Task ID**: T10  
**Phase**: Phase 4 - Migration and Integration  
**Priority**: P0-Critical  
**Estimated Effort**: 2.0 person-days (PERT; calibrated 0.3–0.9 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-30  
**Last Updated**: 2026-12-30

## Description

Write the classified rules into the orgModel through edps-orgmodel-update and replace the 14 sections with pointers.

## Objectives

- The real orgModel proves the format

## Detailed Requirements

Covers R-003, R-005, R-015, R-017, R-021 (goals SC-001, SC-005).

- **FR-10.1**: rules.md and rules.json in each model that has rules
- **FR-10.2**: The 14 Business Rules sections replaced by pointers
- **FR-10.3**: Navigation pages and indexes rebuilt

## Acceptance Criteria

- [x] The alignment round shows no new errors
- [x] Hierarchy validation and the lifecycle check pass
- [x] Every one of the 63 statements is migrated or recorded as left out

## Dependencies

- T04 (Apply accepted rules with edps-orgmodel-update)
- T05 (Check rules in the alignment round)
- T09 (Classify the orgModel's existing rules with the owner)

## Outcome

58 rules in 14 models through `apply_rules.py`; the 14 sections are pointers; navigation rebuilt. Alignment output unchanged, lifecycles 0 findings, hierarchy findings unchanged, rules 0 errors and 4 earlier RL-10 warnings. See [orgmodel-update-summary.md](../artifacts/Analysis/orgmodel-update-summary.md).
