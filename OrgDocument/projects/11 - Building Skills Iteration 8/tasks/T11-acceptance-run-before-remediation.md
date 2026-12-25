# T11 - Acceptance Run Before Remediation

**Task ID**: T11
**Phase**: Phase 4 - Acceptance Before Remediation
**Priority**: P0
**Estimated Effort**: 1.13 person-days (PERT 0.75/1/2, confidence 80%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: testing
**Created**: 2026-12-14
**Last Updated**: 2026-12-15  
**Started**: 2026-12-15  
**Completed**: 2026-12-15

## Description

On this branch's unchanged orgModel, run hierarchy-validation and edps-compliance with the new rules, the schema validator, the backfill preview, the lint and the suite, and record the results against the acceptance baseline.

## Detailed Requirements

- **Requirements**: R-021, R-023, R-024, R-028, R-037, R-041 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-009 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] HC-1 reports the 46 controls with no disposition — *Done when: Report lists them by model*
- [x] HE-2 reports every business class with no owner; HE-1 reports none — *Done when: Report*
- [x] The compliance status is not COMPLIANT — *Done when: Report*
- [x] Schema 1.3 metadata validates; the backfill preview proposes 11 decomposed and 46 planned and writes nothing — *Done when: Command output and git status*
- [x] Lint and suite pass — *Done when: Output recorded*

## Outcome

Every result matches the baseline; see [acceptance-before-remediation.md](../artifacts/Testing/acceptance-before-remediation.md).

- HC-1 fails for 46 controls (43 in 01, 3 in 03), listed by model; HE-1 passes for all 73 entity participants; HE-2 reports 87 business classes with no owner (82 in 01, 5 in 03); HC-2 and HE-3 pass.
- edps-compliance 1.2.0: NON_COMPLIANT in strict mode (46 HC-1 errors), and not COMPLIANT in relaxed mode either. EP-5 disposition coverage 19 % (11/57).
- Schema 1.3 metadata of 01, 02 and 03 validates. The backfill preview proposes 11 decomposed and 46 planned; `git status` was unchanged afterwards.
- Gate lint 43/43; integration suite 104/104.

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
