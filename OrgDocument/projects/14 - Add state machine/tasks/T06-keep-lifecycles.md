# T06 - Existing skills keep lifecycles and run the check

**Task ID**: T06  
**Phase**: Phase 3 - Integration  
**Priority**: P1-High  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.3–0.6 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

edps-documentation-automation and edps-orgmodel-update keep the Lifecycles section when they write a domain model or collaboration diagram, and run the check afterwards.

## Objectives

- Lifecycles survive model updates

## Detailed Requirements

Covers R-019, R-021 (goals SC-004).

- **FR-06.1**: Both skills' instructions and templates keep an existing Lifecycles section
- **FR-06.2**: After writing, they run the check and report its warnings in their summaries
- **FR-06.3**: Any other skill that writes domain-model.md is found and updated the same way

## Acceptance Criteria

- [ ] A test regenerates a fixture model with a Lifecycles section and keeps it
- [ ] Both skills' summaries list the check's warnings

## Dependencies

- T02 (Read and check lifecycles)
