# T01 - Design the rules format and its checks

**Task ID**: T01  
**Phase**: Phase 1 - Design  
**Priority**: P0-Critical  
**Estimated Effort**: 1.62 person-days (PERT; calibrated 0.2–0.7 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-30  
**Last Updated**: 2026-12-30

## Description

Decide the details the answers leave open and show them to the owner as a design note, with one orgModel model's existing rules worked through in the new format.

## Objectives

- Agree one format, one citation syntax and one set of checks before the skill is written

## Detailed Requirements

Covers R-001, R-002, R-003, R-004, R-005, R-007, R-018, R-019, R-024 (goals SC-001, SC-003, SC-004).

- **FR-01.1**: rules.json and rules.md: model fields, rule fields (ID, statement, kind, applies to, source reference, status), changelog
- **FR-01.2**: The rule ID scheme, its scope and how IDs stay unique across models
- **FR-01.3**: Rule kinds and targets (entity, use case, API operation, lifecycle transition, process); choosing a rule's home
- **FR-01.4**: The source reference's fields and how an unknown source is written
- **FR-01.5**: How use-case scripts, API errors and lifecycle transitions cite a rule, and what the domain model's pointer looks like
- **FR-01.6**: The findings for rules and citations, their severities and wording
- **FR-01.7**: What makes a reference trace-only, and the wording and place of the context rule
- **FR-01.8**: The new skill's name and catalogue place, and what edps-orgmodel-update and edps-domain-extractconcepts change

## Acceptance Criteria

- [ ] A design note in artifacts/Design covers each item above
- [ ] One model's existing rules rewritten in the new format pass the designed checks by hand
- [ ] The owner approves the design

## Dependencies

- None
