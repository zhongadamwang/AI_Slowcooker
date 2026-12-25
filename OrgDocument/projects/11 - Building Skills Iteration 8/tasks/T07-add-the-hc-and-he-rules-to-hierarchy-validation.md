# T07 - Add the HC and HE Rules to hierarchy-validation

**Task ID**: T07
**Phase**: Phase 3 - Checks, Gates and Consumers
**Priority**: P0
**Estimated Effort**: 3.33 person-days (PERT 2/3/6, confidence 65%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: development
**Created**: 2026-12-14
**Last Updated**: 2026-12-15  
**Started**: 2026-12-15  
**Completed**: 2026-12-15

## Description

Add HC-1 (control disposition coverage; ERROR strict, WARNING relaxed), HC-2 (rationale), HE-1 (entity participant resolves), HE-2 (ownership) and HE-3 (carry-down) to hierarchy-validation, with a script that applies them, like check_box_boundaries.py, and unit tests with fixtures for a control with no disposition, an entity with no class and a dropped carry-down class. Classes owned by a planned control are reported as pending allocation.

## Detailed Requirements

- **Requirements**: R-018, R-021, R-022, R-023, R-024, R-025, R-038, R-042 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-005, SC-008 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] SKILL.md defines HC-1, HC-2 and HE-1 to HE-3 with severities — *Done when: Rules section*
- [x] The script reports each rule's findings and exits non-zero on an ERROR — *Done when: Script and tests*
- [x] Fixtures (a), (b) and (c) each fail the right rule — *Done when: Tests pass*
- [x] A missing disposition fails HC-1 in strict mode and warns in relaxed mode — *Done when: Test for both modes*
- [x] A class owned by a planned control is reported as pending allocation, not missing — *Done when: Test*

## Outcome

- `scripts/check_decomposition_coverage.py` applies HC-1, HC-2, HE-1, HE-2 and HE-3 to each process folder given. It reads the tree with `build_metadata.py`'s parser, prints PASS/FAIL per rule and each finding with its location, takes `--relaxed` (HC-1 as a WARNING) and `--json`, and exits 1 on any ERROR.
- SKILL.md defines Groups HC and HE with severities, Step 4b, the report tables, a `pending_allocation` count and remediation rows. No auto-fix: dispositions, owners and exclusions are the model owner's decisions.
- Tests: 18 in `test_check_decomposition_coverage.py`, including fixtures (a) a control with no disposition (HC-1, both modes), (b) an entity with no class (HE-1) and (c) a class dropped in carry-down (HE-3), plus pending allocation, recorded exclusion, `domain_class` mapping, owner from another model and the orgModel baseline. hierarchy-validation 33/33; hierarchy-management 72, org-model-map 35, migration-tools 11, orchestrator 30; suite 103/103; lint 43/43.
- Before remediation on this branch (strict): HC-1 46 errors (01: 43, 03: 3); HC-2 0; HE-1 0; HE-2 87 warnings (01: 82, 03: 5; no Owner column anywhere yet); HE-3 0, which passes only because no owners are recorded yet. Model 02 has no diagram participants, so HE-2 skips its 12 classes with an INFO note. Relaxed mode: same counts, HC-1 as warnings, exit 0.
- Wiring the script into the S10 gate and the navigator is T09; edps-compliance's EP-5 is T08.

## Deliverables

- `.github/skills/edps-hierarchy-validation/SKILL.md`
- `.github/skills/edps-hierarchy-validation/scripts/check_decomposition_coverage.py`
- `.github/skills/edps-hierarchy-validation/scripts/test_check_decomposition_coverage.py`

## Dependencies

- T01 - Extend the Metadata Schema to 1.4
- T02 - Read Dispositions and Owners in build_metadata.py

## Risks

- Diagram parsing differs from build_metadata.py — *Mitigation: Reuse build_metadata.py's parser*
