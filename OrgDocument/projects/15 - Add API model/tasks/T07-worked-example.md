# T07 - Add an API-only boundary to the worked example

**Task ID**: T07  
**Phase**: Phase 4 - Worked Example and Integration  
**Priority**: P0-Critical  
**Estimated Effort**: 1.67 person-days (PERT; calibrated 0.4–0.8 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-26  
**Last Updated**: 2026-12-26

## Description

Add a boundary used only by another system to the skills' three-level worked example, with its use-case model, explained empty UI model and API model.

## Objectives

- A complete, generic example of the API model

## Detailed Requirements

Covers R-005, R-006, R-020 (goals SC-002, SC-005).

- **FR-07.1**: The boundary's main.md, domain model, collaboration diagram, use-case model and scripts
- **FR-07.2**: Its empty UI model with a generation note, and its API model from the new skill
- **FR-07.3**: A boundary used by both people and systems, if the design keeps one, with both models

## Acceptance Criteria

- [ ] The example passes alignment
- [ ] Every incoming message has an operation
- [ ] Nothing in this organization's orgModel changes

## Dependencies

- T03 (Create the edps-api-generatemodel skill)
