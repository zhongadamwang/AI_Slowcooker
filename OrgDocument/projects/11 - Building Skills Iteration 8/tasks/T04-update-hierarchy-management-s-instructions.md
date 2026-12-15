# T04 - Update hierarchy-management's Instructions

**Task ID**: T04
**Phase**: Phase 2 - Skill Instructions
**Priority**: P0
**Estimated Effort**: 1.13 person-days (PERT 0.75/1/2, confidence 80%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: documentation
**Created**: 2026-12-14
**Last Updated**: 2026-12-14

## Description

Make every control need a disposition: add the %% Disposition: syntax, the step that lists sibling controls with no disposition after a decomposition and asks for one, every Level 0 and Level 1 control as a candidate with the message threshold from Level 2 down, the Sub-Processes listing of every control, and decision 1 (a control may stay a leaf at any level).

## Detailed Requirements

- **Requirements**: R-001, R-006, R-007, R-008, R-009, R-010, R-046 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-002 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] SKILL.md says each control needs one of the four dispositions and how it is recorded — *Done when: Text and an example in SKILL.md and decomposition-patterns.md*
- [ ] The decompose operation ends by asking about sibling controls with no disposition — *Done when: Step in SKILL.md*
- [ ] scale-management.md applies the message threshold only from Level 2 down — *Done when: Rule text updated*
- [ ] navigation.md's Sub-Processes table lists every control, with links or disposition and rationale — *Done when: Template updated*

## Deliverables

- `.github/skills/hierarchy-management/SKILL.md`
- `.github/skills/hierarchy-management/references/scale-management.md`
- `.github/skills/hierarchy-management/references/navigation.md`
- `.github/skills/hierarchy-management/references/decomposition-patterns.md`

## Dependencies

- T01 - Extend the Metadata Schema to 1.4

## Risks

- The skill becomes longer and harder to follow — *Mitigation: Put syntax and examples in references; keep SKILL.md to the rule and the step*
