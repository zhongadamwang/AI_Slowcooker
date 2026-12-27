# T04 - Check API model references in the alignment round

**Task ID**: T04  
**Phase**: Phase 3 - Alignment Checks  
**Priority**: P0-Critical  
**Estimated Effort**: 1.62 person-days (PERT; calibrated 0.4–0.8 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-26  
**Last Updated**: 2026-12-26

## Description

Load api-model.json in the alignment validator and check each operation's references.

## Objectives

- Broken references fail the round

## Detailed Requirements

Covers R-009, R-017 (goals SC-003).

- **FR-04.1**: Load api-model.json beside the other models, with its content hash
- **FR-04.2**: Each operation's use case resolves in the boundary's use-case model; each entity in its domain model; boundary_ref names the boundary
- **FR-04.3**: An API model only for a software boundary

## Acceptance Criteria

- [ ] Tests for each reference that can fail
- [ ] Existing validator tests pass unchanged

## Dependencies

- T02 (Add the API model to the alignment contract)
