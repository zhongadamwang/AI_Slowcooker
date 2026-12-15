# T09 - Gate S10 on HC-1, Navigator Suggestion and Lint

**Task ID**: T09
**Phase**: Phase 3 - Checks, Gates and Consumers
**Priority**: P0
**Estimated Effort**: 1.67 person-days (PERT 1/1.5/3, confidence 70%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: integration
**Created**: 2026-12-14
**Last Updated**: 2026-12-14

## Description

Make the orchestrator's S10 completion gate need HC-1 to pass for the process, add the navigator's "decompose [control]" suggestion for planned controls (could priority), and add the new rules to integration-testing's gate lint.

## Detailed Requirements

- **Requirements**: R-031, R-036, R-045 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-007, SC-008 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] hierarchy-management/gate.json has a hard check that runs HC-1 — *Done when: Gate fails on a process with a control with no disposition*
- [ ] run_gate.py supports the check, with a test — *Done when: test_run_gate.py*
- [ ] The navigator suggestion is described, or deferred if could items are ruled out — *Done when: edps-skill-navigator SKILL.md*
- [ ] run_gate.py --lint and the integration suite pass — *Done when: Lint and suite output*

## Deliverables

- `.github/skills/hierarchy-management/gate.json`
- `.github/skills/edps-workflow-orchestrator/scripts/run_gate.py`
- `.github/skills/edps-skill-navigator/SKILL.md`
- `.github/skills/integration-testing/scripts/run_suite.py`

## Dependencies

- T07 - Add the HC and HE Rules to hierarchy-validation

## Risks

- The S10 gate fails on processes that predate dispositions — *Mitigation: Relaxed archetypes treat HC-1 as soft; the backfill gives a quick path*
