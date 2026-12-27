# T02 - Add the API model to the alignment contract

**Task ID**: T02  
**Phase**: Phase 2 - The API Model Skill  
**Priority**: P0-Critical  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.3–0.5 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-26  
**Last Updated**: 2026-12-26

## Description

Extend the cross-model alignment contract with the API model's shape, its place in the boundary folder and the rules the validator applies.

## Objectives

- One normative description the skill and the validator share

## Detailed Requirements

Covers R-012, R-014, R-017 (goals SC-001, SC-003).

- **FR-02.1**: A contract section for the API model: shape, references, when it applies
- **FR-02.2**: File and folder layout gains api-model.md and api-model.json
- **FR-02.3**: Round report: the API model's hash in source_model_versions and 'api' in affected_models
- **FR-02.4**: Compatibility notes: no change to the use-case, UI and screen models

## Acceptance Criteria

- [x] The contract describes every rule the design names: Section 2.3 (which boundaries need an API model), Section 3.4 (shape, entity references, matching the collaboration diagram, findings A1–A9), Section 4.2 (`api_model` and `collaboration_model` versions, `api` and `collaboration` in affected models), Section 4.3 (PASS), Section 5 (layout), Section 6.1 (compatibility), ownership row, S46 allocation and glossary
- [x] Existing fixtures still pass unchanged: run_fixtures.py 5/5; the alignment skill's 54 tests pass

## Work Done (2026-12-26)

- `cross-model-alignment-contract.md` 1.2.0 → 1.3.0, additive only; no project or task names in the new text.

## Dependencies

- T01 (Design the API model and its checks)
