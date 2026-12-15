# T12 - Owner Decisions on Dispositions and Ownership

**Task ID**: T12
**Phase**: Phase 5 - Model Remediation and Close
**Priority**: P0
**Estimated Effort**: 1.67 person-days (PERT 1/1.5/3, confidence 60%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: research
**Created**: 2026-12-14
**Last Updated**: 2026-12-14

## Description

Review the backfill preview with the owner and record a disposition and rationale for each of the 46 controls, the owner of each business class (including model 01's shared classes), and which planned controls, if any, are decomposed in this project.

## Detailed Requirements

- **Requirements**: R-012, R-046, R-050 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-010 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] Every one of the 46 controls has an owner-chosen disposition and rationale — *Done when: Decision list in artifacts/Analysis*
- [ ] Every business class in 01, its children and 03 has an owner — *Done when: Ownership list*
- [ ] The set of controls to decompose in this project is agreed — *Done when: Recorded as a design decision*

## Deliverables

- `artifacts/Analysis/disposition-decisions.md`

## Dependencies

- T03 - Add the Backfill Preview
- T11 - Acceptance Run Before Remediation

## Risks

- Many planned controls make the remediation large — *Mitigation: Decompose in this project only what the owner chooses; the rest stays planned*
