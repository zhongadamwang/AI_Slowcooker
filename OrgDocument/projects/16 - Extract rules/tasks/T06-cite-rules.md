# T06 - Cite rules from use-case scripts and API errors

**Task ID**: T06  
**Phase**: Phase 3 - Citations and Checks  
**Priority**: P0-Critical  
**Estimated Effort**: 1.67 person-days (PERT; calibrated 0.3–0.8 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-30  
**Last Updated**: 2026-12-30

## Description

Let use-case scripts and API model errors cite rules by ID, check the citations in the alignment round, and show them in the worked example.

## Objectives

- One rule stated once and cited where it applies

## Detailed Requirements

Covers R-011, R-012, R-022 (goals SC-003).

- **FR-06.1**: Citation syntax in use-case scripts (preconditions, alternative paths) and API errors
- **FR-06.2**: edps-usecase-generatemodel and edps-api-generatemodel cite rules instead of restating them
- **FR-06.3**: A citation of a missing rule fails the round
- **FR-06.4**: The api-only-boundary worked example gains rules and citations

## Acceptance Criteria

- [ ] Tests for a resolved and a missing citation
- [ ] The worked example passes alignment and still renders exactly

## Dependencies

- T05 (Check rules in the alignment round)
