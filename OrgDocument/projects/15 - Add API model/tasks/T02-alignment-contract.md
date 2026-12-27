# T02 - Add the API model to the alignment contract

**Task ID**: T02  
**Phase**: Phase 2 - The API Model Skill  
**Priority**: P0-Critical  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.3–0.5 h)  
**Status**: Not Started  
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

- [ ] The contract describes every rule the design names
- [ ] Existing fixtures still pass unchanged

## Dependencies

- T01 (Design the API model and its checks)
