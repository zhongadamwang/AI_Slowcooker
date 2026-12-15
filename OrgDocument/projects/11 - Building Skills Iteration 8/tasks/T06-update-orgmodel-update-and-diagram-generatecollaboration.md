# T06 - Update orgmodel-update and diagram-generatecollaboration

**Task ID**: T06
**Phase**: Phase 2 - Skill Instructions
**Priority**: P1
**Estimated Effort**: 0.83 person-days (PERT 0.5/0.75/1.5, confidence 80%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: documentation
**Created**: 2026-12-14
**Last Updated**: 2026-12-14

## Description

Define orgmodel-update §4 "Validate entity references" as the entity-resolution and ownership checks, with findings in the update report. Add the diagram rule that entity participants are individual entities, and the advisory for a device or system typed entity (could priority).

## Detailed Requirements

- **Requirements**: R-019, R-020, R-047 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-003, SC-005 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] orgmodel-update §4 has the algorithm, severity and report section — *Done when: SKILL.md §4*
- [ ] diagram-generatecollaboration says entity participants are individual business entities — *Done when: stereotype-classification.md*
- [ ] The device/system advisory is described, or recorded as deferred if the owner rules could items out — *Done when: stereotype-classification.md or a note in the task*

## Deliverables

- `.github/skills/orgmodel-update/SKILL.md`
- `.github/skills/diagram-generatecollaboration/references/stereotype-classification.md`

## Dependencies

- T05 - Update documentation-automation for Ownership and Carry-Down

## Risks

- Two skills describe the same check differently — *Mitigation: Both point to hierarchy-validation's HE-1 and HE-2 definitions*
