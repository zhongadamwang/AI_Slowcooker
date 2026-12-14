# Effort Estimates — PRJ-10 Building Skills Iteration 7

**Generated**: 2026-12-13  
**Methods**: PERT three-point estimates and complexity scoring. No historical data: no earlier project recorded actual effort, so the interval is widened by 1.5.  
**Unit**: person-days for one person working on this project full time

## Summary

- **Expected total**: 29.82 person-days (optimistic 18.5, most likely 27.5, pessimistic 50.5)
- **Standard deviation**: 1.89 days (widened: 2.83)
- **80% interval**: 26.19 to 33.45 days; **95% interval**: 24.27 to 35.37 days
- **Critical path** (unlimited people): T01 → T02 → T03 → T06 → T07 → T09 → T10, 18.15 days

## Task Estimates

| Task | Title | O | M | P | Expected | SD | Complexity points | Confidence |
|---|---|---|---|---|---|---|---|---|
| T01 | Inventory the Current Models | 1 | 1.5 | 3 | 1.67 | 0.33 | 2.25 | 75% |
| T02 | Design the Target Model Structure | 1.5 | 2 | 4 | 2.25 | 0.42 | 2.75 | 72% |
| T03 | Rebuild Model 01's Top Level | 2 | 2.5 | 5 | 2.83 | 0.50 | 3.0 | 70% |
| T04 | Model the Initialization, Requirements, Domain and Planning Children | 3 | 5 | 9 | 5.33 | 1.00 | 2.5 | 68% |
| T05 | Model the Change, Compliance and Orchestration Children | 2 | 3.5 | 6 | 3.67 | 0.67 | 2.5 | 68% |
| T06 | Model the Design and Visualization Child | 4 | 6 | 10 | 6.33 | 1.00 | 3.5 | 60% |
| T07 | Turn Model 02 into a Pointer | 0.75 | 1 | 2 | 1.12 | 0.21 | 2.25 | 70% |
| T08 | Model 03 as Org Model Maintenance and Viewing | 1.5 | 2.5 | 4.5 | 2.67 | 0.50 | 2.5 | 72% |
| T09 | Validate the Whole Model Tree | 2 | 2.5 | 5 | 2.83 | 0.50 | 3.0 | 62% |
| T10 | Owner Walkthrough and Close | 0.75 | 1 | 2 | 1.12 | 0.21 | 1.75 | 75% |

## Rationale

- **T01**: Read about 1,900 lines of model 01 plus models 02 and 03, and assign each step, diagram, participant and test case a destination. Mostly careful reading; the destinations come from the D-4 table. Risks: Some content fits no child cleanly (medium impact, medium probability).
- **T02**: Draft model 01's top diagram, boundary types and the depth rule for eight children, and model 03's participants. Design judgement on a fixed child list. Risks: The child split needs rework once drafted (medium impact, low probability).
- **T03**: Rewrite model 01's top level files and run eight hierarchy-management decompositions; stubs then need checking against the guard rules. Risks: Decomposition and documentation-automation stubs need manual repair (medium impact, medium probability).
- **T04**: Four children, about 1.25 days each for six model files and test cases; content partly exists in model 01 today. Risks: Overlap between children takes rework (medium impact, medium probability).
- **T05**: Three children at the same rate as T04; the change and compliance skills are well documented. Risks: Overlap with model 03's maintenance cycle (low impact, medium probability).
- **T06**: Fifteen skills, the UI prototyping content folded in from model 02, and likely its own children (each a full folder). The largest and least certain task. Risks: Branch needs more children than expected (high impact, medium probability); Model 02 content does not map cleanly (medium impact, medium probability).
- **T07**: Small content change; the effort is in checking that the skills accept a pointer folder and fixing links. Risks: A skill rejects a pointer-only model folder (high impact, low probability).
- **T08**: One level, a cycle that is already documented in the org-model-map guide and the skills; plus renaming links. Risks: Old name appears in many project records (low impact, medium probability).
- **T09**: Running five checks is quick; fixing what they find across about 15 folders is the uncertain part. Risks: Many findings across the new folders (medium impact, medium probability).
- **T10**: One walkthrough session, small follow-up changes and a short summary. Risks: The walkthrough asks for structural changes (high impact, low probability).

## By Category

| Category | Tasks | Effort (days) |
|---|---|---|
| research | 1 | 1.67 |
| design | 1 | 2.25 |
| development | 5 | 20.83 |
| integration | 1 | 1.12 |
| testing | 2 | 3.95 |

## Assumptions

- One person does all the work, full time. No team velocity is used.
- Effort covers modeling with the existing skills (orgmodel-update, hierarchy-management, documentation-automation) and running their checks; no skill changes (R-042).
- The owner is available for the reviews at M1, M2 and M6 within a day of asking.
- Risk is built into the pessimistic point; no separate risk multiplier is applied.
