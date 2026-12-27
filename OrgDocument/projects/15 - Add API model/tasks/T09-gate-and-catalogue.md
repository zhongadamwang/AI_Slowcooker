# T09 - Gate, catalogue and integration

**Task ID**: T09  
**Phase**: Phase 4 - Worked Example and Integration  
**Priority**: P1-High  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.3–0.5 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-26  
**Last Updated**: 2026-12-26

## Description

Give the new skill a completion gate, catalogue it in the workflow orchestrator after the use-case model, and point the neighbouring skills to it.

## Objectives

- The new skill is a first-class EDPS skill

## Detailed Requirements

Covers R-011, R-012 (goals SC-004, SC-005).

- **FR-09.1**: gate.json: api-model.json exists and its shape is valid for each boundary that needs one
- **FR-09.2**: Orchestrator catalogue entry and modeling-round order; INDEX.md and README.md rows
- **FR-09.3**: edps-usecase-generatemodel, edps-ui-generatemodel and edps-model-validatealignment name it where they hand on

## Acceptance Criteria

- [x] Gate lint passes: 47/47
- [x] run_suite.py passes: 134/134
- [x] The gate passes on the worked example and fails on a broken API model: it fails on `api-missing-model` (files missing) and on a copy of the example with an operation's message removed

## Work Done (2026-12-26)

- Orchestrator (2.4.0): S46 in the Design & Visualization order, conditional on a software boundary with an automated actor; S39 validates S32/S40/S46; Modeling Rounds and `--boundary` gate notes include S46.
- Hand-on lines: edps-usecase-generatemodel 0.2.1 (`interaction` also decides the API model; S46 downstream), edps-ui-generatemodel 0.2.1 (automated actors' interface is the API model; S46 alongside); edps-model-validatealignment names it upstream (T04).

## Dependencies

- T03 (Create the edps-api-generatemodel skill)
- T04 (Check API model references in the alignment round)
