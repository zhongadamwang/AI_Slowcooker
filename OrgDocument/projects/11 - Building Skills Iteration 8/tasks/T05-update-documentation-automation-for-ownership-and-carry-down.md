# T05 - Update documentation-automation for Ownership and Carry-Down

**Task ID**: T05
**Phase**: Phase 2 - Skill Instructions
**Priority**: P0
**Estimated Effort**: 1.67 person-days (PERT 1/1.5/3, confidence 70%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: documentation
**Created**: 2026-12-14
**Last Updated**: 2026-12-14

## Description

Change Step 6 so domain-model.md has a domain class diagram of business entities, kept apart from the participant summary, and an entities table with an Owner column. When a control is decomposed, carry down every class it owns with its name and entity ID, or record why a class is left out. List every control in Sub-Processes, list individual entities in diagrams, and replace the checklist item "class count equals participant count" with the resolution and carry-down checks.

## Detailed Requirements

- **Requirements**: R-010, R-011, R-012, R-014, R-015, R-016, R-017, R-047 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-002, SC-003, SC-004 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] Step 6 describes the class diagram and the participant summary separately — *Done when: SKILL.md Step 6*
- [ ] The domain-model template has an Owner column and an exclusions list — *Done when: Template in SKILL.md*
- [ ] The carry-down rule names what is kept (name, entity ID) and how an exclusion is recorded — *Done when: Step 6 text*
- [ ] The old checklist item is gone and the new checks are listed — *Done when: Validation Checklist section*

## Deliverables

- `.github/skills/documentation-automation/SKILL.md`

## Dependencies

- T01 - Extend the Metadata Schema to 1.4

## Risks

- Ownership is unclear for classes several controls use — *Mitigation: Say the owner is the one control whose scope holds the class; others reference it*
