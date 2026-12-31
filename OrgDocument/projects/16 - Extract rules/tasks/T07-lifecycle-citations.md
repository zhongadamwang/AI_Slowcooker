# T07 - Let lifecycle transitions cite rules

**Task ID**: T07  
**Phase**: Phase 3 - Citations and Checks  
**Priority**: P2-Medium  
**Estimated Effort**: 0.54 person-days (PERT; calibrated 0.1–0.2 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-30  
**Last Updated**: 2026-12-30

## Description

Allow a lifecycle transition to cite a rule, and have the lifecycle check report a cited rule that does not exist.

## Objectives

- Guards on transitions point to their rules

## Detailed Requirements

Covers R-011, R-022 (goals SC-003).

- **FR-07.1**: Citation syntax in the Lifecycles section
- **FR-07.2**: check_lifecycles.py reports a citation of a missing rule

## Acceptance Criteria

- [ ] Tests for a resolved and a missing citation
- [ ] The orgModel's lifecycles still pass

## Dependencies

- T05 (Check rules in the alignment round)
