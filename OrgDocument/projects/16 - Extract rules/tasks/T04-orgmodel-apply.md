# T04 - Apply accepted rules with edps-orgmodel-update

**Task ID**: T04  
**Phase**: Phase 2 - Rules Format and Skill  
**Priority**: P0-Critical  
**Estimated Effort**: 1.62 person-days (PERT; calibrated 0.2–0.7 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-30  
**Last Updated**: 2026-12-30

## Description

Let edps-orgmodel-update write accepted rules into the model folders and replace the domain model's Business Rules section with a pointer.

## Objectives

- One writer to the orgModel, as for every other change

## Detailed Requirements

Covers R-009, R-017, R-023 (goals SC-002).

- **FR-04.1**: Write rules.md and rules.json in a rule's home model, adding to existing rules and keeping IDs
- **FR-04.2**: Replace the Business Rules section with the designed pointer
- **FR-04.3**: Allowed in hierarchy-managed folders as a targeted edit, like class placement
- **FR-04.4**: place_classes.py and the lifecycle format still find their sections

## Acceptance Criteria

- [ ] Tests for adding rules, a revised rule and the pointer
- [ ] Existing hierarchy-management and lifecycle tests pass

## Dependencies

- T03 (Create the rules extraction skill)
