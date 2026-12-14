# T06 - Model the Design and Visualization Child

**Task ID**: T06  
**Phase**: Phase 2 - Model 01  
**Priority**: P0  
**Estimated Effort**: 6.33 person-days (PERT 4/6/10, confidence 60%)  
**Status**: Completed  
**Assigned**: Unassigned  
**Category**: development  
**Created**: 2026-12-13  
**Last Updated**: 2026-12-13  
**Started**: 2026-12-13  
**Completed**: 2026-12-13

## Description

Model the Design and Visualization child of model 01, including UI prototype skill development folded in from model 02 (D-2). Apply the depth rule: decompose into its own children (for example modeling, use-case and UI models, UI prototyping) where its diagram calls for it, and give every resulting folder the full per-folder content. Move model 02's useful domain model and vocabulary content here.

## Detailed Requirements

- **Requirements**: R-010, R-016, R-017, R-018, R-019, R-021, R-022, R-023, R-024, R-025, R-026, R-027, R-028, R-029, R-030, R-031, R-032, R-033, R-034 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-002, SC-004, SC-005 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] UI prototype skill development is modeled in this child or one of its children — *Done when: The screen-* skills appear as participants; model 02's domain classes and vocabulary terms that still apply are present here*
- [x] The depth rule is applied and recorded: children are created only where the diagram has more than about 7 control steps or a multi-skill step — *Done when: A note in the child's main.md naming its children, or why there are none*
- [x] Every folder in this branch meets the per-folder definition of done and has its boundary_type confirmed — *Done when: Each R-021 to R-034 item and R-019 checked per folder*

## Deliverables

- orgModel/01 Design and Visualization branch

## Dependencies

- T03 - Rebuild Model 01's Top Level

## Risks

- 15 skills make this the largest branch — *Mitigation: Split by sub-group early; the schedule should treat it as the critical path*

## Result

The Design and Visualization branch is four folders: [05](../../../orgModel/01/05/main.md) and its children [05/01 Process Modeling and Hierarchy](../../../orgModel/01/05/01/main.md), [05/02 Use-Case and UI Models](../../../orgModel/01/05/02/main.md) and [05/03 UI Prototyping](../../../orgModel/01/05/03/main.md).

- **Depth rule**: 05 has 15 skills, so it is split into three children; each child has 3 to 6 single-skill controls and is not split again. Recorded in 05's main.md and as a `%% Not decomposed:` comment in each child's diagram.
- **UI prototyping (D-2)**: the six screen-* skills are the controls of 05/03. Model 02's classes are summarized in 05/02 and 05/03 with model 02 as their home (DD-001), and its 26 vocabulary terms are carried into those two vocabularies.
- **Test cases**: 05/01 carries model 01's 34 old cases (tc-diagram, tc-bv, tc-hierarchy, tc-docauto) with their ids and status, plus tc-migration-001 and tc-map-001. 05, 05/02 and 05/03 have new cases, one or more per step (51 cases in the branch).
- **Shared entities**: ModelFolder and UIModel are used by two sibling children, so they are also participants of 05; `build_metadata.py` accepts an id repeated from an ancestor but not from a sibling.

**Per-folder definition of done** (05, 05/01, 05/02, 05/03): R-021 to R-027 and R-029 to R-033 met in each folder; R-028 not applicable (no scenario diagrams); R-034 met (metadata valid). Vocabulary checked by script against every label and class. R-019: all four are `software`.

**Checks**: `build_metadata.py --index` no errors; metadata schema valid; HX-6 and HN-5 pass; org model map 15 models on 4 levels, 24 entities all with a class, 40 relationships, 0 warnings; link check 0 broken; lint 43/43; suite 102/102.

**Finding for T09**: `model-validatealignment --root orgModel/01` reports an error for each of the 11 boundaries, because it requires a use-case model in every `software` boundary in a round's scope. The PRJ-10 checks (R-035 to R-040) do not include this validator, and no project runs a modeling round on these boundaries, but it is a consequence of DD-006 the owner should know about. To be decided at T09.
