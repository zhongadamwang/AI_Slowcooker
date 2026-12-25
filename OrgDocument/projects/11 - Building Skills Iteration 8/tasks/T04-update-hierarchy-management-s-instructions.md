# T04 - Update hierarchy-management's Instructions

**Task ID**: T04
**Phase**: Phase 2 - Skill Instructions
**Priority**: P0
**Estimated Effort**: 1.13 person-days (PERT 0.75/1/2, confidence 80%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: documentation
**Created**: 2026-12-14
**Last Updated**: 2026-12-15  
**Started**: 2026-12-15  
**Completed**: 2026-12-15

## Description

Make every control need a disposition: add the %% Disposition: syntax, the step that lists sibling controls with no disposition after a decomposition and asks for one, every Level 0 and Level 1 control as a candidate with the message threshold from Level 2 down, the Sub-Processes listing of every control, and decision 1 (a control may stay a leaf at any level).

## Detailed Requirements

- **Requirements**: R-001, R-006, R-007, R-008, R-009, R-010, R-046 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-002 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] SKILL.md says each control needs one of the four dispositions and how it is recorded — *Done when: Text and an example in SKILL.md and decomposition-patterns.md*
- [x] The decompose operation ends by asking about sibling controls with no disposition — *Done when: Step in SKILL.md*
- [x] scale-management.md applies the message threshold only from Level 2 down — *Done when: Rule text updated*
- [x] navigation.md's Sub-Processes table lists every control, with links or disposition and rationale — *Done when: Template updated*

## Outcome

- SKILL.md: new section "Every Control Needs a Disposition" (the four dispositions, how each is recorded, the `%% Disposition:` syntax, and decision 1: full decomposition is not the target, a control standing for a system may stay a leaf). New Step 6a: after a decomposition, list the sibling controls with no disposition and ask for one each. Step 5 and 7a: the Sub-Processes table lists every control. Rollback replaces the link row with a disposition row and asks for a disposition.
- references/decomposition-patterns.md: "Recording Dispositions" with a worked diagram, the three comment forms and when to choose each.
- references/scale-management.md: every undecided control at Level 0 and 1 is a candidate; `decomposition_candidate_min_interactions` applies only from Level 2 down; leaf-by-decision and out-of-scope controls are never candidates. hierarchy-metadata-schema.md's field descriptions say the same.
- references/navigation.md: the Sub-Processes template has a Control column and lists every control — link rows for decomposed ones, then disposition and rationale (or "not recorded") for the others.
- Script (R-008/R-009, noted in T02): `build_metadata.py` now applies the same candidate rule, including Level 0 controls of the root diagram in `scale_management.decomposition_candidates`. 4 new tests; hierarchy-management 85/85; other skills unchanged; suite 104/104; lint 43/43.
- On this branch the refresh rewrote 01 and 03 metadata (still 1.3, valid): candidates went from 2 to 30 in 01 (29 at Level 1, 1 at Level 2) and from 0 to 3 in 03 (its Level 0 controls), plus timestamps; the process indexes and `hierarchy-index.json` changed only in timestamps.
- Not done here: the parent `main.md` Sub-Processes tables in the orgModel are not yet rewritten to the new template; that is remediation (T13).

## Deliverables

- `.github/skills/edps-hierarchy-management/SKILL.md`
- `.github/skills/edps-hierarchy-management/references/scale-management.md`
- `.github/skills/edps-hierarchy-management/references/navigation.md`
- `.github/skills/edps-hierarchy-management/references/decomposition-patterns.md`

## Dependencies

- T01 - Extend the Metadata Schema to 1.4

## Risks

- The skill becomes longer and harder to follow — *Mitigation: Put syntax and examples in references; keep SKILL.md to the rule and the step*
