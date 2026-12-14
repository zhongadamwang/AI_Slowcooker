# T02 - Design the Target Model Structure

**Task ID**: T02  
**Phase**: Phase 1 - Inventory & Target Structure  
**Priority**: P0  
**Estimated Effort**: 2.25 person-days (PERT 1.5/2/4, confidence 72%)  
**Status**: Completed  
**Assigned**: Unassigned  
**Category**: design  
**Created**: 2026-12-13  
**Last Updated**: 2026-12-13  
**Started**: 2026-12-13  
**Completed**: 2026-12-13

## Description

Fix the target design: model 01's top collaboration diagram with its eight control participants and their order (which sets their folder numbers), the actors and external-system boundaries at each level (D-5), the proposed boundary_type for each child, which children get their own children under the depth rule, and model 03's participants. Record the decisions so later tasks follow one design.

## Detailed Requirements

- **Requirements**: R-006, R-014, R-015, R-016, R-017, R-018, R-019, R-020, R-046 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-005 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] Model 01's top diagram is drafted with exactly eight control participants, one per child in the D-4 table — *Done when: target-structure.md in artifacts/Analysis with the draft Mermaid diagram*
- [x] Each child has a proposed boundary_type (software or non-software) with a one-line reason — *Done when: A table in target-structure.md*
- [x] The depth rule is applied to each child, with the children that get their own children named — *Done when: A table in target-structure.md; Design and Visualization assessed against R-018*
- [x] Model 03's actors, boundaries, controls and entities are drafted — *Done when: A section in target-structure.md*
- [x] No participant names a person; external systems are boundaries — *Done when: Checked against the T01 participant list*

## Deliverables

- artifacts/Analysis/target-structure.md

## Dependencies

- T01 - Inventory the Current Models

## Risks

- The eight-child design proves awkward once modeled — *Mitigation: Record changes as design decisions; re-plan through change-management if the child list changes*

## Result

[target-structure.md](../artifacts/Analysis/target-structure.md) with decisions [DD-001 to DD-005](../artifacts/Analysis/design-decisions.md). Model 01 gets 8 children; only Design and Visualization is decomposed again, into 3 (15 model folders in all, 3 levels below the root). Both draft diagrams parse with build_metadata.py and build_map_data.py on a scratch copy (no errors; the missing-class warnings are expected until T03 to T08 write the classes). The owner's review of the four ▶ points is the M1 milestone.
