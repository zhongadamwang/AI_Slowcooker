# T09 - Classify the orgModel's existing rules with the owner

**Task ID**: T09  
**Phase**: Phase 4 - Migration and Integration  
**Priority**: P0-Critical  
**Estimated Effort**: 2.17 person-days (PERT; calibrated 0.3–1.0 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-30  
**Last Updated**: 2026-12-30

## Description

Go through the 63 statements in the 14 Business Rules sections: classify each, choose its home and targets, and trace its source.

## Objectives

- Every existing statement has a decided place

## Detailed Requirements

Covers R-001, R-006, R-015, R-018 (goals SC-005).

- **FR-09.1**: Each statement: business rule, constraint, process policy or design decision; kept, moved or left out
- **FR-09.2**: Home model and targets for each kept rule
- **FR-09.3**: Source traced through the projects' requirements and git history, or marked unknown

## Acceptance Criteria

- [ ] A classification table in artifacts/Analysis covers all 63 statements
- [ ] The owner approves the classification

## Dependencies

- T02 (Add rules to the alignment contract)
