# T10 - Link each model folder to its pages

**Task ID**: T10  
**Phase**: Phase 4 - Integration  
**Priority**: P1-High  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.3–0.6 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

Each model folder's main.md links to its level's map and navigator. The skills that create model folders write the link; a one-time pass adds it to the existing folders; the orgModel's hierarchy index links to the organization-level pages.

## Objectives

- Pages are one click away from the model

## Detailed Requirements

Covers R-031, R-032, R-033 (goals SC-002).

- **FR-10.1**: Link line added to the main.md templates of the skills that create model folders (edps-project-document-management, edps-hierarchy-management, edps-documentation-automation)
- **FR-10.2**: edps-hierarchy-management writes the organization-level links into hierarchy-index.md
- **FR-10.3**: The 14 existing model folders get the link once

## Acceptance Criteria

- [ ] Every model folder's main.md links to two pages that exist after the build
- [ ] A newly decomposed folder gets the link from the skill
- [ ] hierarchy-index.md links to the organization-level pages

## Dependencies

- T01 (Design the per-level pages and the Model navigation folder)
