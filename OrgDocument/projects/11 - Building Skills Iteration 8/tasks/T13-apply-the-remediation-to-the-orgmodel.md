# T13 - Apply the Remediation to the orgModel

**Task ID**: T13
**Phase**: Phase 5 - Model Remediation and Close
**Priority**: P0
**Estimated Effort**: 4.0 person-days (PERT 2.5/3.5/7.5, confidence 55%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: integration
**Created**: 2026-12-14
**Last Updated**: 2026-12-14

## Description

Write the decisions into this branch's orgModel: %% Disposition: comments, Sub-Processes rows, Owner columns, carried-down classes or exclusions, domain_class mappings where names differ, and any agreed decompositions with documentation-automation. Refresh the metadata.

## Detailed Requirements

- **Requirements**: R-049, R-051, R-052 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-010 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] Every control has a disposition in the diagram and the metadata — *Done when: build_metadata.py --check reports nothing stale*
- [ ] Every business class has an owner and every carry-down passes — *Done when: HE-2 and HE-3 report nothing*
- [ ] Agreed decompositions have full child models — *Done when: S10 gate passes*

## Deliverables

- `OrgDocument/orgModel/01`
- `OrgDocument/orgModel/03`

## Dependencies

- T12 - Owner Decisions on Dispositions and Ownership

## Risks

- Hand edits drift from the metadata — *Mitigation: Use the confirmed backfill to write, then --check*
