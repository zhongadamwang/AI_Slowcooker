# T02 - Read and check lifecycles

**Task ID**: T02  
**Phase**: Phase 2 - The Lifecycle Skill  
**Priority**: P0-Critical  
**Estimated Effort**: 2.17 person-days (PERT; calibrated 0.7–1.3 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

Create the new skill with a reader for the Lifecycles section of a domain-model.md and the structural checks.

## Objectives

- A checker any orgModel can run

## Detailed Requirements

Covers R-003, R-007, R-018, R-020, R-021 (goals SC-002, SC-005).

- **FR-02.1**: New skill folder with SKILL.md, scripts and tests; organization-generic
- **FR-02.2**: Read each stateDiagram-v2 block of a Lifecycles section into states and transitions with their labels
- **FR-02.3**: Structural checks: valid syntax, one initial state, every state reachable from it, a lifecycle only for a class defined in that file
- **FR-02.4**: Report as text and JSON with check codes; exit codes for errors

## Acceptance Criteria

- [x] Fixtures for each check pass and fail as designed (23 tests in `test_lifecycle_format.py`)
- [x] The checker runs over the whole orgModel in under a second (15 files in 0.04 s; no Lifecycles sections yet, so no findings)
- [x] No mention of this project in the skill

## Work Done (2026-12-25)

- New skill `edps-entity-lifecycle` 0.1.0 (S45): `SKILL.md`, [lifecycle format 1.0](../../../../.github/skills/edps-entity-lifecycle/references/lifecycle-format.md), `scripts/lifecycle_format.py` and its tests.
- The reader takes each `### <Class>` block of a `## Lifecycles` section into states (with display names), transitions (with labels and file lines) and the "changes without a state change" entries; it reads the `Without a lifecycle` table; it finds the classes a file defines from its Entities table.
- Checks LC-1 to LC-4 (errors) and LC-7 (warning) with file lines; text or `--json`; exit 1 on errors.
- To keep the integration suite passing, the skill gets a starter gate (the orgModel index exists) and its catalogue entry now rather than in T07: orchestrator 2.3.0 (S45, Domain), INDEX 2.13.0, README row. T07 gives the gate its real checks.
- run_suite 126/126; gate lint 46/46.

## Dependencies

- T01 (Design the lifecycle notation and the checks)
