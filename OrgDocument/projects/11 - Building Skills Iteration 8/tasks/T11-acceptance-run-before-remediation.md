# T11 - Acceptance Run Before Remediation

**Task ID**: T11
**Phase**: Phase 4 - Acceptance Before Remediation
**Priority**: P0
**Estimated Effort**: 1.13 person-days (PERT 0.75/1/2, confidence 80%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: testing
**Created**: 2026-12-14
**Last Updated**: 2026-12-14

## Description

On this branch's unchanged orgModel, run hierarchy-validation and edps-compliance with the new rules, the schema validator, the backfill preview, the lint and the suite, and record the results against the acceptance baseline.

## Detailed Requirements

- **Requirements**: R-021, R-023, R-024, R-028, R-037, R-041 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-009 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] HC-1 reports the 46 controls with no disposition — *Done when: Report lists them by model*
- [ ] HE-2 reports every business class with no owner; HE-1 reports none — *Done when: Report*
- [ ] The compliance status is not COMPLIANT — *Done when: Report*
- [ ] Schema 1.3 metadata validates; the backfill preview proposes 11 decomposed and 46 planned and writes nothing — *Done when: Command output and git status*
- [ ] Lint and suite pass — *Done when: Output recorded*

## Deliverables

- `artifacts/Testing/acceptance-before-remediation.md`

## Dependencies

- T03 - Add the Backfill Preview
- T04 - Update hierarchy-management's Instructions
- T05 - Update documentation-automation for Ownership and Carry-Down
- T06 - Update orgmodel-update and diagram-generatecollaboration
- T08 - Update edps-compliance Scoring
- T09 - Gate S10 on HC-1, Navigator Suggestion and Lint
- T10 - Show Dispositions and Owners in the Org Model Map

## Risks

- Counts differ from the baseline — *Mitigation: Explain each difference before moving on*
