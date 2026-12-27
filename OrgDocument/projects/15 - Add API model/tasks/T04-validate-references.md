# T04 - Check API model references in the alignment round

**Task ID**: T04  
**Phase**: Phase 3 - Alignment Checks  
**Priority**: P0-Critical  
**Estimated Effort**: 1.62 person-days (PERT; calibrated 0.4–0.8 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-26  
**Last Updated**: 2026-12-26

## Description

Load api-model.json in the alignment validator and check each operation's references.

## Objectives

- Broken references fail the round

## Detailed Requirements

Covers R-009, R-017 (goals SC-003).

- **FR-04.1**: Load api-model.json beside the other models, with its content hash
- **FR-04.2**: Each operation's use case resolves in the boundary's use-case model; each entity in its domain model; boundary_ref names the boundary
- **FR-04.3**: An API model only for a software boundary

## Acceptance Criteria

- [x] Tests for each reference that can fail: test_api_alignment.py covers boundary_ref (A4), callers (A5), use cases (A6), entities in reads, changes and fields (A7), unresolved markers and an unreadable api-model.json
- [x] Existing validator tests pass unchanged: the 54 earlier tests pass; validate_round's new arguments are optional

## Work Done (2026-12-26)

- `alignment_loader.py` loads `api-model.json` (APIModelDoc) and `collaboration.md` (CollaborationDoc: participants with their box, messages with their text) and versions both (`api_model`, `collaboration_model`).
- `alignment_validator.py` checks API models (`_check_api_model`); `validate_alignment.py` passes them through. On this organization's orgModel the round's output is identical before and after (11 findings, all missing use-case models, which predate this project).
- edps-model-validatealignment 1.1.1 → 1.2.0: SKILL.md description, inputs, checks table, limits and tests list.

## Dependencies

- T02 (Add the API model to the alignment contract)
