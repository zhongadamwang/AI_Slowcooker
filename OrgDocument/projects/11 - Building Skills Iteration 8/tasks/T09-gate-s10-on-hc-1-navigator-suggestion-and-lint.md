# T09 - Gate S10 on HC-1, Navigator Suggestion and Lint

**Task ID**: T09
**Phase**: Phase 3 - Checks, Gates and Consumers
**Priority**: P0
**Estimated Effort**: 1.67 person-days (PERT 1/1.5/3, confidence 70%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: integration
**Created**: 2026-12-14
**Last Updated**: 2026-12-15  
**Started**: 2026-12-15  
**Completed**: 2026-12-15

## Description

Make the orchestrator's S10 completion gate need HC-1 to pass for the process, add the navigator's "decompose [control]" suggestion for planned controls (could priority), and add the new rules to integration-testing's gate lint.

## Detailed Requirements

- **Requirements**: R-031, R-036, R-045 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-007, SC-008 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] hierarchy-management/gate.json has a hard check that runs HC-1 — *Done when: Gate fails on a process with a control with no disposition*
- [x] run_gate.py supports the check, with a test — *Done when: test_run_gate.py*
- [x] The navigator suggestion is described, or deferred if could items are ruled out — *Done when: edps-skill-navigator SKILL.md*
- [x] run_gate.py --lint and the integration suite pass — *Done when: Lint and suite output*

## Outcome

- `run_gate.py` has a new check type, `hierarchy_rules` (`base_path`, `rules`), which runs hierarchy-validation's `check_decomposition_coverage.py` in-process and passes when no listed rule has an ERROR or WARNING (HC-1 strict; INFO never fails). Lint rejects an empty `rules` list and unknown rule IDs. Documented in `references/gate-schema.md` and the orchestrator's SKILL.md.
- `hierarchy-management/gate.json` (1.2.0) has the hard check `control_dispositions_recorded` with `rules: ["HC-1"]`. Under `rapid`, where S10 is soft, it warns.
- edps-skill-navigator (3.1.0) has a Pending Decompositions section: "decompose [control]" for each control under Pending Sub-Models in the process `hierarchy-index.md`, and recording a disposition first for controls under Not recorded.
- "Gate lint" (R-045): the suite's gate-definition check is `run_gate.py --lint`, which now validates `hierarchy_rules` checks; the suite runs every `test_*.py`, so the T07 tests are already in it.
- Tests: 7 new in `test_run_gate.py` (fails with no disposition, passes when recorded, only listed rules count, needs `--process`, unknown rule, the S10 gate itself, lint). Orchestrator 37/37; hierarchy-management 72, org-model-map 35, hierarchy-validation 33, migration-tools 11; suite 103/103; lint 43/43.
- S10 on this branch, standard: 01 now FAILS on `control_dispositions_recorded` only (HC-1 43; it passed before); 03 fails it too (HC-1 3); 02 passes it (no controls). 02 and 03 already failed S10 before this change, because `boundary_folders_created` needs at least one sub-model folder.
- Open point: `boundary_folders_created` (min 1 sub-model folder) still fails a process whose controls are all leaf-by-decision or out-of-scope, which conflicts with decision 1 (full decomposition is not the target). Not changed here; raised for the owner (T12).

## Deliverables

- `.github/skills/edps-hierarchy-management/gate.json`
- `.github/skills/edps-workflow-orchestrator/scripts/run_gate.py`
- `.github/skills/edps-skill-navigator/SKILL.md`
- `.github/skills/edps-integration-testing/scripts/run_suite.py`

## Dependencies

- T07 - Add the HC and HE Rules to hierarchy-validation

## Risks

- The S10 gate fails on processes that predate dispositions — *Mitigation: Relaxed archetypes treat HC-1 as soft; the backfill gives a quick path*
