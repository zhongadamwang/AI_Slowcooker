# T05 - Check rules in the alignment round

**Task ID**: T05  
**Phase**: Phase 3 - Citations and Checks  
**Priority**: P0-Critical  
**Estimated Effort**: 1.62 person-days (PERT; calibrated 0.2–0.7 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-30  
**Last Updated**: 2026-12-30

## Description

Load rules.json in the alignment validator and check each rule's shape, home, targets and source reference.

## Objectives

- Broken rules fail the round

## Detailed Requirements

Covers R-005, R-006, R-012, R-019 (goals SC-001, SC-003).

- **FR-05.1**: Load rules.json beside the other models, with its content hash
- **FR-05.2**: Each rule's targets resolve in its model; its home is the lowest model it applies to
- **FR-05.3**: Each rule has a source reference or a stated unknown source
- **FR-05.4**: A rule nothing applies to is a warning

## Acceptance Criteria

- [ ] Tests for each check that can fail
- [ ] Existing validator tests pass unchanged

## Dependencies

- T02 (Add rules to the alignment contract)
