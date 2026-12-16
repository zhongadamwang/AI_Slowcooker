# T14 - Recheck the orgModel and Replace the Compliance Report

**Task ID**: T14
**Phase**: Phase 5 - Model Remediation and Close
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

Rerun hierarchy-validation and edps-compliance, rebuild the org model map, run the lint and suite, and write the new compliance report that replaces PRJ-10's as the latest.

## Detailed Requirements

- **Requirements**: R-053 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-010 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] HC-1, HE-1 and HE-3 report nothing; EP-5 coverage is 100% — *Done when: Compliance report*
- [x] The report is marked as replacing PRJ-10 artifacts/Testing/compliance-report.md — *Done when: Report header and a note in PRJ-10's report*
- [x] The map is rebuilt and renders with no console errors — *Done when: OrgDocument/orgModel/org-model-map.html*

## Outcome

- [Hierarchy validation](../artifacts/Testing/hierarchy-validation-report.md): every HV/HX/HN/HC/HE rule passes, 0 errors and 0 warnings; HC-1, HE-1 and HE-3 report nothing.
- [Compliance](../artifacts/Testing/compliance-report.md): **COMPLIANT**, 15 of 15 with the PRJ-10 VR-1 exception (GitHub box in 01/01) carried forward by owner decision ([DD-010](../artifacts/Analysis/design-decisions.md)); 14 of 15 (NEEDS_ATTENTION) without it. EP-5 disposition coverage 100% (57/57).
- Both reports are marked as replacing PRJ-10's, and PRJ-10's reports carry a superseded note linking here.
- The org model map was rebuilt (format 2.1) and checked in the browser: 50 entities, all owned, 0 placeholders, sub-models drawn inside their parent, no console errors; its 46 tests pass.

## Deliverables

- `artifacts/Testing/compliance-report.md`
- `artifacts/Testing/hierarchy-validation-report.md`
- `OrgDocument/orgModel/org-model-map.html`

## Dependencies

- T13 - Apply the Remediation to the orgModel

## Risks

- New findings appear late — *Mitigation: Fix in T13 before writing the final report*
