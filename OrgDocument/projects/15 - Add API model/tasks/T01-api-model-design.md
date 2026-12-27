# T01 - Design the API model and its checks

**Task ID**: T01  
**Phase**: Phase 1 - Design  
**Priority**: P0-Critical  
**Estimated Effort**: 1.62 person-days (PERT; calibrated 0.4–0.8 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-26  
**Last Updated**: 2026-12-26

## Description

Decide the details the answers leave open and show them to the owner as a design note with a worked API model for a small example boundary.

## Objectives

- Agree one shape and one set of checks before the skill is written

## Detailed Requirements

Covers R-001, R-002, R-003, R-004, R-005, R-007, R-013, R-014, R-015, R-016 (goals SC-001, SC-002, SC-003).

- **FR-01.1**: api-model.json and api-model.md: model fields, operation fields (ID, name, use case, entities read and changed, request, response, errors, the message it answers), changelog
- **FR-01.2**: Request and response data in domain terms: entity references, fields, and how a field that is not an entity property is written
- **FR-01.3**: Which boundaries need an API model: the actor kinds and interactions that count; a boundary used by both people and systems
- **FR-01.4**: How an operation is matched to collaboration messages, and which participant is the boundary's entry point
- **FR-01.5**: The alignment findings for API models, their severities and wording, and how a missing API model is reported
- **FR-01.6**: The new skill's name, its catalogue place after edps-usecase-generatemodel, and what stays unchanged in the UI and use-case skills

## Acceptance Criteria

- [x] A design note in artifacts/Design covers each item above: [api-model-design.md](../artifacts/Design/api-model-design.md)
- [x] A worked API model for an example boundary passes the designed checks by hand: OP-001 of "Service Status API" (§3–§5) names an automated caller, a use case, resolving entities and the message it answers
- [x] The owner approves the design: "Yes, I approve the design and three decision" (2026-12-26), with D-1 (a scheduled trigger counts as a caller), D-2 (self-contained worked example in the new skill) and D-3 (the mixed boundary as a fixture)

## Dependencies

- None
