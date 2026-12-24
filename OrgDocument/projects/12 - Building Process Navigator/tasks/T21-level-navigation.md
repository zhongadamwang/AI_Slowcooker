# T21 - Move between levels and processes

**Task ID**: T21  
**Phase**: Phase 3 - The Page  
**Priority**: P0-Critical  
**Estimated Effort**: 2.75 person-days (PERT 1.5/2.5/5, confidence 84%)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-24  
**Last Updated**: 2026-12-24

## Description

Let the user open any process, step into a decomposed control to play its sub-scene, and step back to the parent at the step they left; a breadcrumb shows where they are. The organization's domain model's classes appear as the shared items they are.

## Objectives

- Every level of every process is reachable from the page

## Detailed Requirements

Covers R-011, R-012, R-019 (goals SC-001).

- **FR-21.1**: Process picker with every process in the data
- **FR-21.2**: Step into a decomposed control; back returns to the same step of the parent
- **FR-21.3**: Breadcrumb from the process to the current level
- **FR-21.4**: Organization master data items marked as shared

## Acceptance Criteria

- [ ] From the process picker, every scene can be reached by stepping in
- [ ] Stepping back returns to the parent at the step that was left

## Dependencies

- T18 (Render a scene on the stage)
