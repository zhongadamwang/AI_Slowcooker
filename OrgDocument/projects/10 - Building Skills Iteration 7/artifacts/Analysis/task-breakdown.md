# Task Breakdown — PRJ-10 Building Skills Iteration 7

## Project Overview
Improve the organization's process models (orgModel 01, 02 and 03) to the accepted definition of a well-developed orgModel. 10 tasks in 4 phases, derived from requirements R-001 to R-046 and success criteria SC-001 to SC-008. Effort is estimated separately by plan-estimateeffort.

## Phase Breakdown

### Phase 1 - Inventory & Target Structure
Map today's models onto the accepted structure and fix the target design before any model is changed.

| Task | Title | Category | Priority | Depends On | Requirements |
|---|---|---|---|---|---|
| [T01](../../tasks/T01-inventory-the-current-models.md) | Inventory the Current Models | research | P0 | None | R-001, R-006, R-008, R-014, R-029, R-046 |
| [T02](../../tasks/T02-design-the-target-model-structure.md) | Design the Target Model Structure | design | P0 | T01 | R-006, R-014, R-015, R-016, R-017, R-018 … |

### Phase 2 - Model 01
Rebuild model 01 around EDPS skill development and model its eight children.

| Task | Title | Category | Priority | Depends On | Requirements |
|---|---|---|---|---|---|
| [T03](../../tasks/T03-rebuild-model-01-top-level.md) | Rebuild Model 01's Top Level | development | P0 | T02 | R-007, R-008, R-014, R-015, R-019, R-021 … |
| [T04](../../tasks/T04-model-the-initialization-requirements-domain-and-planning-children.md) | Model the Initialization, Requirements, Domain and Planning Children | development | P0 | T03 | R-021, R-022, R-023, R-024, R-025, R-026 … |
| [T05](../../tasks/T05-model-the-change-compliance-and-orchestration-children.md) | Model the Change, Compliance and Orchestration Children | development | P0 | T03 | R-021, R-022, R-023, R-024, R-025, R-026 … |
| [T06](../../tasks/T06-model-the-design-and-visualization-child.md) | Model the Design and Visualization Child | development | P0 | T03 | R-010, R-016, R-017, R-018, R-019, R-021 … |

### Phase 3 - Models 02 and 03
Turn model 02 into a pointer and model 03 as Org Model Maintenance and Viewing.

| Task | Title | Category | Priority | Depends On | Requirements |
|---|---|---|---|---|---|
| [T07](../../tasks/T07-turn-model-02-into-a-pointer.md) | Turn Model 02 into a Pointer | integration | P1 | T06 | R-006, R-011, R-003, R-004 |
| [T08](../../tasks/T08-model-03-as-org-model-maintenance-and-viewing.md) | Model 03 as Org Model Maintenance and Viewing | development | P0 | T02 | R-012, R-013, R-020, R-021, R-022, R-023 … |

### Phase 4 - Validation & Sign-off
Check the whole tree and the map, then the owner's walkthrough.

| Task | Title | Category | Priority | Depends On | Requirements |
|---|---|---|---|---|---|
| [T09](../../tasks/T09-validate-the-whole-model-tree.md) | Validate the Whole Model Tree | testing | P0 | T04, T05, T07, T08 | R-003, R-004, R-034, R-035, R-036, R-037 … |
| [T10](../../tasks/T10-owner-walkthrough-and-close.md) | Owner Walkthrough and Close | testing | P0 | T09 | R-001, R-002, R-005, R-041 |

## Dependency Analysis

```mermaid
flowchart LR
    T01 --> T02
    T02 --> T03
    T03 --> T04
    T03 --> T05
    T03 --> T06
    T06 --> T07
    T02 --> T08
    T04 --> T09
    T05 --> T09
    T07 --> T09
    T08 --> T09
    T09 --> T10
```

**Provisional critical path**: T01 → T02 → T03 → T06 → T07 → T09 → T10. The Design and Visualization branch (T06) is expected to be the largest piece of work.

**Parallel tracks**: T04 and T05 run beside T06 once T03 is done; T08 can start as soon as T02 is done.

**Per-folder definition of done**: R-021 to R-034 apply to every model folder, so T03, T04, T05, T06 and T08 all cite them.

### Requirements Not Covered by a Task

- R-009: Out of scope: a people-training model is created only if the organization later finds it trains people this way
- R-043: Out of scope: PRJ-08's code
- R-044: Out of scope: other organizations' models
- R-045: Out of scope: PRJ-08 sample test models

## Risk Assessment

| Task | Risk | Mitigation |
|---|---|---|
| T01 | Content is lost because it fits no child | Every item gets a destination or an explicit removal entry |
| T02 | The eight-child design proves awkward once modeled | Record changes as design decisions; re-plan through change-management if the child list changes |
| T03 | documentation-automation stubs overwrite hand-written content | Follow orgmodel-update's EDPS-Hierarchy Guard; fill stubs, do not regenerate filled files |
| T04 | Children duplicate each other's steps | Each step belongs to one child; the others reference it |
| T05 | Overlap with model 03 (orgmodel-update, hierarchy refresh) | Model 01 shows the skills; model 03 shows the maintenance cycle and refers to them |
| T06 | 15 skills make this the largest branch | Split by sub-group early; the schedule should treat it as the critical path |
| T07 | Skills expect full model files in every model folder | Check build_metadata and hierarchy-validation on the pointer early; raise a change if a skill blocks it |
| T08 | PRJ-08 records refer to the old name | Update PRJ-08's link text only; leave its history entries |
| T09 | The number of cross-model relationships needed is not stated (open question) | Record the count; ask the owner if it looks thin |
| T10 | The walkthrough asks for structural changes late | Show the map to the owner after T03 and T06 as well |

Open questions from [goals.md](goals.md) that affect the plan: the exact depth limit (R-016), how many cross-model relationships are enough (R-040), and how a newcomer's understanding is judged (R-002).
