# T14 - Derive participant roles and the items passed

**Task ID**: T14  
**Phase**: Phase 1 - Scene Data  
**Priority**: P0-Critical  
**Estimated Effort**: 1.67 person-days (PERT 1/1.5/3, confidence 84%)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-24  
**Last Updated**: 2026-12-24

## Description

Add to the scene data what the figures and items need. Roles: an actor that is the parent process calling down is marked as such, any other actor is a person. Items: a message from a control to an entity that starts Read is an input from that entity, one that starts Write, Update or Create is a deliverable into it, and a reply carries what the steps since its request wrote. Each item names its entity's class, through domain_class where set, so it can be drawn with that entity's icon.

## Objectives

- Each step knows which figure moves and what it carries

## Detailed Requirements

Covers R-006, R-007, R-015, R-018 (goals SC-002, SC-003).

- **FR-14.1**: Parent-process actor: the actor whose id is the control that the parent model decomposes into this model
- **FR-14.2**: Verbs Read (input) and Write, Update, Create (deliverable); the models are read as they are
- **FR-14.3**: A reply's items: what was written between its request and the reply
- **FR-14.4**: A message to an entity with another verb is shown with its caption and no item, and reported

## Acceptance Criteria

- [ ] In model 01/03, the actor Domain Analysis is a parent process and Developer is a person
- [ ] In model 01/03, 'Write the proposals' gives a deliverable item for New Concept Proposal
- [ ] A fixture reply carries exactly the items written since its request
- [ ] Every entity message in the current orgModel yields an item or a reported exception

## Dependencies

- T13 (Build scene data from every process)
