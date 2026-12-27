# T07 - Add an API-only boundary to the worked example

**Task ID**: T07  
**Phase**: Phase 4 - Worked Example and Integration  
**Priority**: P0-Critical  
**Estimated Effort**: 1.67 person-days (PERT; calibrated 0.4–0.8 h)  
**Status**: Complete  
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

- [x] The example passes alignment: validate_alignment.py over it reports PASS
- [x] Every incoming message has an operation: two messages from Customer CRM, OP-001 and OP-002
- [x] Nothing in this organization's orgModel changes: git shows no change under OrgDocument/orgModel

## Work Done (2026-12-26)

- `edps-api-generatemodel/examples/api-only-boundary/`: "Service Status API" (BND-STATUS-API), self-contained as the owner chose (D-2): main.md, domain model (E-030 to E-032), collaboration diagram, use-case model with UC-001 and UC-002 and their scripts, an empty UI model with its note, and the API model rendered by `api_model.py`; README with how each operation was derived. The gate passes on it.
- SKILL.md gains a Worked example section; skill 0.1.0 → 0.2.0.

## Dependencies

- T03 (Create the edps-api-generatemodel skill)
