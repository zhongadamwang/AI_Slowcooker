# T12 - Owner Decisions on Dispositions and Ownership

**Task ID**: T12
**Phase**: Phase 5 - Model Remediation and Close
**Priority**: P0
**Estimated Effort**: 1.67 person-days (PERT 1/1.5/3, confidence 60%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: research
**Created**: 2026-12-14
**Last Updated**: 2026-12-15  
**Started**: 2026-12-15  
**Completed**: 2026-12-15

## Description

Review the backfill preview with the owner and record a disposition and rationale for each of the 46 controls, the owner of each business class (including model 01's shared classes), and which planned controls, if any, are decomposed in this project.

## Detailed Requirements

- **Requirements**: R-012, R-046, R-050 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-010 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] Every one of the 46 controls has an owner-chosen disposition and rationale — *Done when: Decision list in artifacts/Analysis*
- [x] Every business class in 01, its children and 03 has an owner — *Done when: Ownership list*
- [x] The set of controls to decompose in this project is agreed — *Done when: Recorded as a design decision*

## Outcome

The owner's decisions are in [disposition-decisions.md](../artifacts/Analysis/disposition-decisions.md) and DD-006 to DD-009.

- All 46 controls: `leaf-by-decision`, "one skill; not decomposed further (PRJ-10 DD-005)", recording the `%% Not decomposed:` note each already carried (DD-006).
- All 87 business classes in 01, its children and 03 have an owner (DD-007). 14 were judgement calls; 19 classes whose participant is re-declared from a parent model are owned by the control that uses them, because hierarchy-validation counts a re-declared participant as the parent's. Two carry-down exclusions: UIPrototype (01/05/03) and OrgModel (01/05/01).
- No control is decomposed in this project (DD-008).
- S10 open point from T09: `boundary_folders_created` becomes conditional on there being a decomposed control; implemented in T13 (DD-009).
- Dry run of all of this on a scratch copy of the orgModel: HC-1, HC-2, HE-1, HE-2 and HE-3 pass in strict mode for 01, 02 and 03.

## Deliverables

- `artifacts/Analysis/disposition-decisions.md`

## Dependencies

- T03 - Add the Backfill Preview
- T11 - Acceptance Run Before Remediation

## Risks

- Many planned controls make the remediation large — *Mitigation: Decompose in this project only what the owner chooses; the rest stays planned*
