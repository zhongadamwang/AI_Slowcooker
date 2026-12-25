# T06 - Update orgmodel-update and diagram-generatecollaboration

**Task ID**: T06
**Phase**: Phase 2 - Skill Instructions
**Priority**: P1
**Estimated Effort**: 0.83 person-days (PERT 0.5/0.75/1.5, confidence 80%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: documentation
**Created**: 2026-12-14
**Last Updated**: 2026-12-15  
**Started**: 2026-12-15  
**Completed**: 2026-12-15

## Description

Define orgmodel-update §4 "Validate entity references" as the entity-resolution and ownership checks, with findings in the update report. Add the diagram rule that entity participants are individual entities, and the advisory for a device or system typed entity (could priority).

## Detailed Requirements

- **Requirements**: R-019, R-020, R-047 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-003, SC-005 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] orgmodel-update §4 has the algorithm, severity and report section — *Done when: SKILL.md §4*
- [x] diagram-generatecollaboration says entity participants are individual business entities — *Done when: stereotype-classification.md*
- [x] The device/system advisory is described, or recorded as deferred if the owner rules could items out — *Done when: stereotype-classification.md or a note in the task*

## Outcome

- orgmodel-update 1.2.0, §4: "Validate entity references" is now the Entity References check: refresh the metadata, run hierarchy-validation's `check_decomposition_coverage.py --json --relaxed` on each changed process, and apply HE-1 (ERROR: fix it when this run introduced the entity, else report) and HE-2 (WARNING: add the owner when clear, else report). Findings go to a new `### Entity References` table in `orgmodel-update-summary.md`; unresolved HE-1 errors go under Next Steps. It points to hierarchy-validation's definitions instead of restating them.
- orgmodel-update's domain-model structure has the `## Entities` table with an Owner column and the `## Carry-Down Exclusions` table; updates keep both and keep `%% Decomposition:`/`%% Disposition:` comments, with one entity participant per business class.
- diagram-generatecollaboration `references/stereotype-classification.md`: an entity is one business entity; new Rule 5 (individual entities, no aggregate or list mapping); storage-named participants are to be named after the class they hold; and the could-priority advisory for a device or system typed `entity` (PLC, HMI, SCADA, ERP and similar) asking to confirm entity, control or actor. SKILL.md's pointer mentions both.
- No orgModel entity on this branch matches the device/system patterns. Suite 104/104; lint 43/43.

## Deliverables

- `.github/skills/edps-orgmodel-update/SKILL.md`
- `.github/skills/edps-diagram-generatecollaboration/references/stereotype-classification.md`

## Dependencies

- T05 - Update documentation-automation for Ownership and Carry-Down

## Risks

- Two skills describe the same check differently — *Mitigation: Both point to hierarchy-validation's HE-1 and HE-2 definitions*
