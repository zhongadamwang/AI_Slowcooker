# T09: Skill tests no longer depend on this repository's orgModel

**Task ID**: T09  
**Phase**: Phase 0 - Entity Placement Fixes  
**Priority**: P2-Medium  
**Estimated Effort**: 0.5 day  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-23  
**Last Updated**: 2026-12-23

## Description

`UpdateStepTest` copies the real orgModel and expects folder `01`; the hierarchy-validation baseline test now always skips ([entity placement feedback](../artifacts/Source%20Materials/EDPS%20skills%20feedback%20entity%20placement.md), other issues).

## Objectives

- The skill suites pass in a repository without our orgModel, and still check ours when present

## Detailed Requirements

- **FR-09.1**: `UpdateStepTest` builds its tree from fixtures
- **FR-09.2**: Replace the baseline test with one that checks the orgModel passes HC and HE in strict mode when present

## Acceptance Criteria

- [ ] Suites pass with `OrgDocument/orgModel` moved aside
- [ ] No skill file (`.github/skills/`) mentions this project, its tasks or its change records

## Dependencies

- None
