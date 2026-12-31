# T11 - Gate, catalogue and integration

**Task ID**: T11  
**Phase**: Phase 4 - Migration and Integration  
**Priority**: P1-High  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.2–0.5 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-30  
**Last Updated**: 2026-12-30

## Description

Give the new skill a completion gate, catalogue it in the workflow orchestrator, and point the neighbouring skills to it.

## Objectives

- The new skill is a first-class EDPS skill

## Detailed Requirements

Covers R-016, R-023 (goals SC-002).

- **FR-11.1**: gate.json for the rules proposal and model
- **FR-11.2**: Orchestrator catalogue entry and order; INDEX.md and README.md rows
- **FR-11.3**: The analysis skills (sanitize, ingest, goals, W5H, domain concepts) hand rules on to it

## Acceptance Criteria

- [x] Gate lint passes
- [x] run_suite.py passes
- [x] The gate passes on a valid rules file and fails on a broken one

## Dependencies

- T03 (Create the rules extraction skill)
- T04 (Apply accepted rules with edps-orgmodel-update)

## Outcome

The gate (from T03) passes on this project's proposal; `test_rules_gate.py` shows it passing a valid proposal and failing one without sources or without its Markdown. S47 is in the standard workflow after S06 (orchestrator 2.5.0) and in the suite's standard list; INDEX.md (2.15.0) and README.md have its rows; sanitize, ingest, goals, W5H and domain concepts hand their rules on to it. Suite 141/141, lint 48/48.
