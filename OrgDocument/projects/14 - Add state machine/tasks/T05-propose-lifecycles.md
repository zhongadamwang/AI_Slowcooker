# T05 - Propose draft lifecycles

**Task ID**: T05  
**Phase**: Phase 2 - The Lifecycle Skill  
**Priority**: P1-High  
**Estimated Effort**: 1.67 person-days (PERT; calibrated 0.5–1.0 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

Draft a lifecycle for an entity from the model, to preview and then add to its class home's domain-model.md.

## Objectives

- Start each lifecycle from the model, not a blank page

## Detailed Requirements

Covers R-017, R-021 (goals SC-003).

- **FR-05.1**: Draft states and transitions from the entity's status values and the messages that change it, in the order the diagrams give them
- **FR-05.2**: Preview by default; --apply adds the block to the Lifecycles section and changes nothing else in the file
- **FR-05.3**: A draft passes the structural and message checks

## Acceptance Criteria

- [ ] A draft for a fixture entity passes the checks
- [ ] Applying twice changes nothing
- [ ] The rest of the domain-model.md is byte for byte unchanged

## Dependencies

- T03 (Compare lifecycles with the messages)
- T04 (Find the entities that need a lifecycle)
