# T06 - Model the Design and Visualization Child

**Task ID**: T06  
**Phase**: Phase 2 - Model 01  
**Priority**: P0  
**Estimated Effort**: 6.33 person-days (PERT 4/6/10, confidence 60%)  
**Status**: Not Started  
**Assigned**: Unassigned  
**Category**: development  
**Created**: 2026-12-13  
**Last Updated**: 2026-12-13

## Description

Model the Design and Visualization child of model 01, including UI prototype skill development folded in from model 02 (D-2). Apply the depth rule: decompose into its own children (for example modeling, use-case and UI models, UI prototyping) where its diagram calls for it, and give every resulting folder the full per-folder content. Move model 02's useful domain model and vocabulary content here.

## Detailed Requirements

- **Requirements**: R-010, R-016, R-017, R-018, R-019, R-021, R-022, R-023, R-024, R-025, R-026, R-027, R-028, R-029, R-030, R-031, R-032, R-033, R-034 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-002, SC-004, SC-005 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] UI prototype skill development is modeled in this child or one of its children — *Done when: The screen-* skills appear as participants; model 02's domain classes and vocabulary terms that still apply are present here*
- [ ] The depth rule is applied and recorded: children are created only where the diagram has more than about 7 control steps or a multi-skill step — *Done when: A note in the child's main.md naming its children, or why there are none*
- [ ] Every folder in this branch meets the per-folder definition of done and has its boundary_type confirmed — *Done when: Each R-021 to R-034 item and R-019 checked per folder*

## Deliverables

- orgModel/01 Design and Visualization branch

## Dependencies

- T03 - Rebuild Model 01's Top Level

## Risks

- 15 skills make this the largest branch — *Mitigation: Split by sub-group early; the schedule should treat it as the critical path*
