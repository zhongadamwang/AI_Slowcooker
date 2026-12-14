# T01 - Inventory the Current Models

**Task ID**: T01  
**Phase**: Phase 1 - Inventory & Target Structure  
**Priority**: P0  
**Estimated Effort**: 1.67 person-days (PERT 1/1.5/3, confidence 75%)  
**Status**: Completed  
**Assigned**: Unassigned  
**Category**: research  
**Created**: 2026-12-13  
**Last Updated**: 2026-12-13  
**Started**: 2026-12-13  
**Completed**: 2026-12-13

## Description

Go through models 01, 02 and 03 and record, for every process step, collaboration diagram, participant, class, vocabulary term and test case, where it goes in the accepted structure: one of model 01's eight children, model 03, or removal as people-training content (D-1). List the entities with no class, the participants that name people or tools, and every link in OrgDocument that points into models 02 and 03.

## Detailed Requirements

- **Requirements**: R-001, R-006, R-008, R-014, R-029, R-046 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-004 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] Every process step, diagram, participant and test case of models 01 to 03 is listed with its destination: a named child of 01, model 03, or removed — *Done when: model-inventory.md in artifacts/Analysis, with the search commands used*
- [x] The people-training content to remove is listed item by item — *Done when: A removal list in the inventory, covering learning paths, mentoring, assessments and HR / Learning Dept*
- [x] Every entity without a same-named class, and every participant that names a person, is listed — *Done when: Lists in the inventory, checked against the map build's no-class warnings*
- [x] Every link into models 02 and 03 from OrgDocument and the skills is listed — *Done when: A link list in the inventory, used by T07 and T08*

## Deliverables

- artifacts/Analysis/model-inventory.md

## Dependencies

- None

## Risks

- Content is lost because it fits no child — *Mitigation: Every item gets a destination or an explicit removal entry*

## Result

[model-inventory.md](../artifacts/Analysis/model-inventory.md): every step, diagram, participant, class, term and test case of models 01 to 03 has a destination; 17 test cases, 8 steps and 2 diagrams are people-training content to remove. Six findings for T02 and M1, the main one F-1: three skills read the UI model classes from `orgModel/02/domain-model.md`, which conflicts with making model 02 a pointer (D-2) unless the file stays.
