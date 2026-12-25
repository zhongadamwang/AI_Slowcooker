# T05 - Update documentation-automation for Ownership and Carry-Down

**Task ID**: T05
**Phase**: Phase 2 - Skill Instructions
**Priority**: P0
**Estimated Effort**: 1.67 person-days (PERT 1/1.5/3, confidence 70%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: documentation
**Created**: 2026-12-14
**Last Updated**: 2026-12-15  
**Started**: 2026-12-15  
**Completed**: 2026-12-15

## Description

Change Step 6 so domain-model.md has a domain class diagram of business entities, kept apart from the participant summary, and an entities table with an Owner column. When a control is decomposed, carry down every class it owns with its name and entity ID, or record why a class is left out. List every control in Sub-Processes, list individual entities in diagrams, and replace the checklist item "class count equals participant count" with the resolution and carry-down checks.

## Detailed Requirements

- **Requirements**: R-010, R-011, R-012, R-014, R-015, R-016, R-017, R-047 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-002, SC-003, SC-004 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] Step 6 describes the class diagram and the participant summary separately — *Done when: SKILL.md Step 6*
- [x] The domain-model template has an Owner column and an exclusions list — *Done when: Template in SKILL.md*
- [x] The carry-down rule names what is kept (name, entity ID) and how an exclusion is recorded — *Done when: Step 6 text*
- [x] The old checklist item is gone and the new checks are listed — *Done when: Validation Checklist section*

## Outcome

- documentation-automation 1.2.0, Step 6: the template has a Domain Class Diagram of business entities only, an `## Entities` table with an `Owner` column, an optional `## Carry-Down Exclusions` table (`Class`, `Reason`) and a separate Participant Summary of roles. The text says the two are not counted against each other.
- Ownership: one owner per class — the control or entity of the same model whose scope holds it; other users only reference it; ask the user when unclear.
- Carry-down: every class the decomposed control owns goes into the child with its class name and entity ID unchanged (attributes may be refined) and an owner in the child, or into Carry-Down Exclusions with a reason.
- Step 5: keep `%% Decomposition:` and `%% Disposition:` comments as written, add no disposition comments in a new diagram, and declare one entity participant per business class (no aggregates). Step 3: Sub-Processes and Decomposition Status list every control with a link or its disposition and rationale.
- Validation Checklist: "class count equals participant count" replaced by HE-1 resolution, HE-2 owner, HE-3 carry-down, individual entities, class diagram vs participant summary, comments kept, and a `check_decomposition_coverage.py --relaxed` run.
- Checked: the template, filled in for a three-level fixture, is read by `build_metadata.py` (1.4, owners and the exclusion recorded) and passes the HC/HE check with no findings. Suite 104/104; lint 43/43.
- Seen, not changed: the existing link to diagram-generatecollaboration's "Naming Conventions for Class Diagrams" has an anchor that does not resolve (that text is bold, not a heading).

## Deliverables

- `.github/skills/edps-documentation-automation/SKILL.md`

## Dependencies

- T01 - Extend the Metadata Schema to 1.4

## Risks

- Ownership is unclear for classes several controls use — *Mitigation: Say the owner is the one control whose scope holds the class; others reference it*
