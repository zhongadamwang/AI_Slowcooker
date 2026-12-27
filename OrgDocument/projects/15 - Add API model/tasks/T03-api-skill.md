# T03 - Create the edps-api-generatemodel skill

**Task ID**: T03  
**Phase**: Phase 2 - The API Model Skill  
**Priority**: P0-Critical  
**Estimated Effort**: 1.67 person-days (PERT; calibrated 0.4–0.8 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-26  
**Last Updated**: 2026-12-26

## Description

Create the new skill that generates and revises a boundary's API model from its use-case, domain and collaboration models.

## Objectives

- API models produced from evidence, not by hand

## Detailed Requirements

Covers R-003, R-004, R-010, R-014, R-019 (goals SC-001, SC-004).

- **FR-03.1**: SKILL.md: inputs, outputs, the generation steps, revision rules keeping operation IDs stable
- **FR-03.2**: A script that checks an api-model.json's shape and writes api-model.md from it
- **FR-03.3**: Runs only for a software boundary used by other systems; says so and stops otherwise
- **FR-03.4**: Organization-generic: no names from this organization or project

## Acceptance Criteria

- [ ] The script accepts the worked API model and rejects broken ones in tests
- [ ] api-model.md is regenerated identically from the JSON
- [ ] Description within the 1,024-character cap

## Dependencies

- T02 (Add the API model to the alignment contract)
