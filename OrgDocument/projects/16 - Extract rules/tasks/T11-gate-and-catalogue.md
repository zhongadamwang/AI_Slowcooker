# T11 - Gate, catalogue and integration

**Task ID**: T11  
**Phase**: Phase 4 - Migration and Integration  
**Priority**: P1-High  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.2–0.5 h)  
**Status**: Not Started  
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

- [ ] Gate lint passes
- [ ] run_suite.py passes
- [ ] The gate passes on a valid rules file and fails on a broken one

## Dependencies

- T03 (Create the rules extraction skill)
- T04 (Apply accepted rules with edps-orgmodel-update)
