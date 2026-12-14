# T03 - Rebuild Model 01's Top Level

**Task ID**: T03  
**Phase**: Phase 2 - Model 01  
**Priority**: P0  
**Estimated Effort**: 2.83 person-days (PERT 2/2.5/5, confidence 70%)  
**Status**: In Progress  
**Assigned**: Unassigned  
**Category**: development  
**Created**: 2026-12-13  
**Last Updated**: 2026-12-13  
**Started**: 2026-12-13

## Description

Rewrite model 01 as the EDPS Skill Development Process: remove the people-training content, write its main.md, process.md, collaboration.md (the T02 top diagram), domain-model.md, vocabulary.md and test cases for the top level, then decompose the eight control participants with hierarchy-management and confirm each child's boundary_type.

## Detailed Requirements

- **Requirements**: R-007, R-008, R-014, R-015, R-019, R-021, R-022, R-023, R-024, R-025, R-026, R-027, R-028, R-029, R-030, R-031, R-032, R-033, R-034 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-004, SC-005 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] No people-training content remains in model 01 — *Done when: Every item on T01's removal list is gone; a search for Mentor, Learning Path and HR finds nothing in orgModel/01*
- [ ] Model 01's top level meets the per-folder definition of done — *Done when: Each R-021 to R-034 item checked for orgModel/01 and recorded*
- [ ] Model 01 has eight child folders, each with a %% Decomposition: comment in the parent diagram — *Done when: hierarchy-metadata.json lists eight decomposed children*
- [ ] Each child's boundary_type is confirmed, not unknown — *Done when: Each child main.md's System Boundary section shows software or non-software*

## Deliverables

- orgModel/01 top-level files
- orgModel/01/01 to orgModel/01/08 child folders

## Dependencies

- T02 - Design the Target Model Structure

## Risks

- documentation-automation stubs overwrite hand-written content — *Mitigation: Follow orgmodel-update's EDPS-Hierarchy Guard; fill stubs, do not regenerate filled files*
