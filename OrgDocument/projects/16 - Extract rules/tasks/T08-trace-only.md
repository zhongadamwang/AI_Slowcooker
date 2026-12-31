# T08 - Make source references trace-only and state the context rule

**Task ID**: T08  
**Phase**: Phase 3 - Citations and Checks  
**Priority**: P1-High  
**Estimated Effort**: 1.62 person-days (PERT; calibrated 0.2–0.7 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-30  
**Last Updated**: 2026-12-30

## Description

Define and check that the orgModel's source references are trace-only, and state the context rule where agents read it.

## Objectives

- An agent can work from the orgModel without the project's files

## Detailed Requirements

Covers R-002, R-007, R-013, R-014, R-020 (goals SC-004).

- **FR-08.1**: Define which fields and lines are trace references (rule source references, Source Requirements lines, See also links)
- **FR-08.2**: A check that flags model content that needs a project file to be understood, as designed
- **FR-08.3**: The context rule in the orchestrator, the navigation skills and the orgModel's root page
- **FR-08.4**: Existing Source Requirements lines are not rewritten

## Acceptance Criteria

- [ ] Tests for the check
- [ ] The context rule appears where the design says
- [ ] No Source Requirements line changed

## Dependencies

- T02 (Add rules to the alignment contract)
