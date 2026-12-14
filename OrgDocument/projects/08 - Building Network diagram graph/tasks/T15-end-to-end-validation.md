# T15 - End-to-End Validation

**Task ID**: T15  
**Phase**: Phase 4 - Maintenance, Validation & Release  
**Priority**: P0  
**Estimated Effort**: 2.25 person-days (PERT 1.5/2/4, confidence 84%)  
**Status**: Completed  
**Assigned**: Unassigned  
**Category**: testing  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-14  
**Completed**: 2026-12-14

## Description

Validate the finished map against the real orgModel and every success criterion SC-001 to SC-008, including the walkthrough checks from T01.

## Detailed Requirements

- **Requirements**: R-001, R-002, R-003, R-004, R-005, R-006, R-007, R-008, R-009, R-010, R-011, R-012, R-013, R-014, R-015, R-016, R-017, R-018, R-019, R-020, R-021 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-002, SC-003, SC-004, SC-005, SC-006, SC-007, SC-008 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] Each success criterion SC-001 to SC-008 has a recorded pass or fail with evidence — *Done when: Validation report in artifacts/Testing*
- [x] Every requirement R-001 to R-021 is traced to a passing check or a recorded exception — *Done when: Traceability table in the report*
- [x] Any failure has a linked change document or follow-up task — *Done when: Links present*

## Progress

- 2026-12-13: Draft [validation report](../artifacts/Testing/validation-report.md). SC-001 to SC-007 pass; SC-008 is open until the owner runs the update step (DD-009). Every requirement R-001 to R-021 is traced to a check in the report; R-021 is open for the same reason. No failures, so no change documents are needed (criterion 3). Evidence: 35 org-model-map tests, map data from the real and test orgModels, a browser walkthrough of both pages, the owner's walkthroughs (M3, T13), the T14 update test, and the suite and gates. Three orgModel content gaps recorded as observations, not map faults.
- Open: criterion 1 waits for SC-008. The owner's review of the guide (T16) is recorded in the same report.

## Deliverables

- Validation report

## Dependencies

- T12 - Build Entity Properties and Cross-Boundary Highlighting
- T13 - Polish the Game-like Feel and Ease of Use
- T14 - Make Map Updates Routine

## Risks

- Subjective criteria are disputed — *Mitigation: Use the checks agreed in T01: project-owner sign-off per requirement for R-017, R-018, R-019 and R-021, recorded pass/fail in the validation report (DD-009 in [design-decisions.md](../artifacts/Analysis/design-decisions.md))*

## Result (2026-12-14)

The validation report is final (2026-12-14): SC-001 to SC-008 pass with evidence, R-001 to R-021 traced, both owner checks recorded.
