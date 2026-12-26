# T07 - Gate, catalogue and suite for the new skill

**Task ID**: T07  
**Phase**: Phase 3 - Integration  
**Priority**: P1-High  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.3–0.6 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-26

## Description

Give the new skill a completion gate, catalogue it in the workflow orchestrator, and add it to the integration suite.

## Objectives

- The new skill is a first-class EDPS skill

## Detailed Requirements

Covers R-020 (goals SC-005).

- **FR-07.1**: gate.json: the check runs clean of errors over the orgModel
- **FR-07.2**: Orchestrator Skill Catalogue entry with its prerequisites; INDEX.md and README.md rows
- **FR-07.3**: Integration suite covers the skill

## Acceptance Criteria

- [x] Gate lint passes
- [x] run_suite.py passes
- [x] The gate passes on a fixture and fails on a broken lifecycle

## Work Done (2026-12-26)

- Gate 1.0.0: the orgModel index exists; a `lifecycle-check.json` report in the project's artifacts, format 1.0, with no errors (hard); every entity that needs a lifecycle has a decision (soft). The report gains an `undecided` count for it.
- The catalogue entry, INDEX and README rows were added in T02; skill 0.4.0 documents the gate.
- `test_gate.py` runs the gate on reports from a built orgModel: it passes a clean one and fails one with an unreachable state.
- On this project, with [lifecycle-check.json](../artifacts/Testing/lifecycle-check.json) written today: PASSED_WITH_WARNINGS, the soft check reporting the 11 entities still undecided (T08, T09).
- run_suite 130/130; gate lint 46/46.

## Dependencies

- T03 (Compare lifecycles with the messages)
- T04 (Find the entities that need a lifecycle)
- T05 (Propose draft lifecycles)
