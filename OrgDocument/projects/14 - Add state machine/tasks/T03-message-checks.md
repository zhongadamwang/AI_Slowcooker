# T03 - Compare lifecycles with the messages

**Task ID**: T03  
**Phase**: Phase 2 - The Lifecycle Skill  
**Priority**: P0-Critical  
**Estimated Effort**: 1.67 person-days (PERT; calibrated 0.5–1.0 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

Warn where the lifecycles and the collaboration diagrams disagree, in both directions.

## Objectives

- Lifecycles and messages stay in step

## Detailed Requirements

Covers R-008, R-010, R-011, R-012, R-013, R-014 (goals SC-002).

- **FR-03.1**: Find each message to an entity in every collaboration diagram, with its verb, and the entity's class home through the hierarchy metadata
- **FR-03.2**: Changing verbs: the Process Navigator's deliverable verbs and the organization's override
- **FR-03.3**: Warn on a changing message with no matching transition, and on a transition naming a message no diagram contains; both warnings, never errors

## Acceptance Criteria

- [ ] Fixtures cover a matched message, an unmatched one, a missing message and an entity used at another level
- [ ] Read messages never warn

## Dependencies

- T02 (Read and check lifecycles)
