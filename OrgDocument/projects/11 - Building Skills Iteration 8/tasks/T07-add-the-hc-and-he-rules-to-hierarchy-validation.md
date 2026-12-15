# T07 - Add the HC and HE Rules to hierarchy-validation

**Task ID**: T07
**Phase**: Phase 3 - Checks, Gates and Consumers
**Priority**: P0
**Estimated Effort**: 3.33 person-days (PERT 2/3/6, confidence 65%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: development
**Created**: 2026-12-14
**Last Updated**: 2026-12-14

## Description

Add HC-1 (control disposition coverage; ERROR strict, WARNING relaxed), HC-2 (rationale), HE-1 (entity participant resolves), HE-2 (ownership) and HE-3 (carry-down) to hierarchy-validation, with a script that applies them, like check_box_boundaries.py, and unit tests with fixtures for a control with no disposition, an entity with no class and a dropped carry-down class. Classes owned by a planned control are reported as pending allocation.

## Detailed Requirements

- **Requirements**: R-018, R-021, R-022, R-023, R-024, R-025, R-038, R-042 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-005, SC-008 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] SKILL.md defines HC-1, HC-2 and HE-1 to HE-3 with severities — *Done when: Rules section*
- [ ] The script reports each rule's findings and exits non-zero on an ERROR — *Done when: Script and tests*
- [ ] Fixtures (a), (b) and (c) each fail the right rule — *Done when: Tests pass*
- [ ] A missing disposition fails HC-1 in strict mode and warns in relaxed mode — *Done when: Test for both modes*
- [ ] A class owned by a planned control is reported as pending allocation, not missing — *Done when: Test*

## Deliverables

- `.github/skills/hierarchy-validation/SKILL.md`
- `.github/skills/hierarchy-validation/scripts/check_decomposition_coverage.py`
- `.github/skills/hierarchy-validation/scripts/test_check_decomposition_coverage.py`

## Dependencies

- T01 - Extend the Metadata Schema to 1.4
- T02 - Read Dispositions and Owners in build_metadata.py

## Risks

- Diagram parsing differs from build_metadata.py — *Mitigation: Reuse build_metadata.py's parser*
