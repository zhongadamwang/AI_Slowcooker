# T02 - Add rules to the alignment contract

**Task ID**: T02  
**Phase**: Phase 2 - Rules Format and Skill  
**Priority**: P0-Critical  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.2–0.5 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-30  
**Last Updated**: 2026-12-30

## Description

Extend the cross-model alignment contract with the rules model's shape, its place in the model folder, citations and the rules the validator applies.

## Objectives

- One normative description the skills and the validator share

## Detailed Requirements

Covers R-003, R-004, R-017, R-019 (goals SC-001, SC-003).

- **FR-02.1**: A contract section for rules: shape, home, source reference, citations
- **FR-02.2**: File layout gains rules.md and rules.json; the domain model's pointer
- **FR-02.3**: Round report: the rules model's hash in source_model_versions
- **FR-02.4**: Compatibility notes: other models change only by optional citations

## Acceptance Criteria

- [ ] The contract describes every rule the design names
- [ ] Existing fixtures still pass unchanged

## Dependencies

- T01 (Design the rules format and its checks)
