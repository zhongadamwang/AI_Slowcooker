# T14 - Recheck the orgModel and Replace the Compliance Report

**Task ID**: T14
**Phase**: Phase 5 - Model Remediation and Close
**Priority**: P0
**Estimated Effort**: 1.13 person-days (PERT 0.75/1/2, confidence 80%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: testing
**Created**: 2026-12-14
**Last Updated**: 2026-12-14

## Description

Rerun hierarchy-validation and edps-compliance, rebuild the org model map, run the lint and suite, and write the new compliance report that replaces PRJ-10's as the latest.

## Detailed Requirements

- **Requirements**: R-053 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-010 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] HC-1, HE-1 and HE-3 report nothing; EP-5 coverage is 100% — *Done when: Compliance report*
- [ ] The report is marked as replacing PRJ-10 artifacts/Testing/compliance-report.md — *Done when: Report header and a note in PRJ-10's report*
- [ ] The map is rebuilt and renders with no console errors — *Done when: OrgDocument/orgModel/org-model-map.html*

## Deliverables

- `artifacts/Testing/compliance-report.md`
- `artifacts/Testing/hierarchy-validation-report.md`
- `OrgDocument/orgModel/org-model-map.html`

## Dependencies

- T13 - Apply the Remediation to the orgModel

## Risks

- New findings appear late — *Mitigation: Fix in T13 before writing the final report*
