# T07 - Gate, catalogue and suite for the new skill

**Task ID**: T07  
**Phase**: Phase 3 - Integration  
**Priority**: P1-High  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.3–0.6 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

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

- [ ] Gate lint passes
- [ ] run_suite.py passes
- [ ] The gate passes on a fixture and fails on a broken lifecycle

## Dependencies

- T03 (Compare lifecycles with the messages)
- T04 (Find the entities that need a lifecycle)
- T05 (Propose draft lifecycles)
