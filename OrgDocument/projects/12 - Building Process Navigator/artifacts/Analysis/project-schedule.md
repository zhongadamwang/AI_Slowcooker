# Project Schedule — PRJ-12 Building Process Navigator

## Schedule Overview

- **Calendar**: uncommitted. No start date was given, so days count from day 0 (working days).
- **Staffing**: one person (the developer, with an AI assistant); the owner reviews T15, T16 and T25.
- **One-person duration**: 34.88 working days, plus a 3.98-day buffer = 38.86 days, on the conventional PERT estimates.
- **Critical path (unconstrained)**: 20.95 days.
- **Calibrated forecast**: 4 – 7 calendar days, at the recorded pace of PRJ-08 and Phase 0 ([estimates](effort-estimates.md)).

## Gantt Chart

```mermaid
gantt
    title PRJ-12 navigator - one person, working days from day 0 (calendar uncommitted)
    dateFormat X
    axisFormat %j
    section Phase 1 - Scene Data
    T12 Create the edps-process-navigator skill :crit, T12, 0, 46656
    T13 Build scene data from every process :T13, 536544, 875231
    T14 Derive participant roles and the items passed :T14, 875231, 1019519
    section Phase 2 - Look and Feel
    T15 Design the scene with the owner :crit, T15, 46656, 284256
    T16 Figure sets per organization :crit, T16, 284256, 536544
    section Phase 3 - The Page
    T17 Assemble the single-page navigator :T17, 1019519, 1163808
    T18 Render a scene on the stage :crit, T18, 1163808, 1451519
    T19 Step through a scene :crit, T19, 1451519, 1739231
    T20 Animate a scene :crit, T20, 1739231, 1940543
    T21 Move between levels and processes :T21, 1940543, 2178143
    T22 Open a model's flow, domain model and sub-processes :T22, 2178143, 2372543
    T23 Link the navigator and the org model map both ways :T23, 2372543, 2516831
    section Phase 4 - Verify and Release
    T24 Test the navigator and complete its gate :crit, T24, 2516831, 2711231
    T25 Walk through the navigator with the owner :crit, T25, 2711231, 2869343
    T26 Document the navigator and close the project :crit, T26, 2869343, 3013631
```

## Critical Path Analysis

Critical path: T12 → T15 → T16 → T18 → T19 → T20 → T24 → T25 → T26 (20.95 days, SD 1.61).

### Critical Tasks

| Task | Title | Duration | Start | Finish |
|---|---|---|---|---|
| T12 | Create the edps-process-navigator skill | 0.54 | 0 | 0.54 |
| T15 | Design the scene with the owner | 2.75 | 0.54 | 3.29 |
| T16 | Figure sets: core, contract, default and this organization's set | 2.92 | 3.29 | 6.21 |
| T18 | Render a scene on the stage | 3.33 | 13.47 | 16.8 |
| T19 | Step through a scene | 3.33 | 16.8 | 20.13 |
| T20 | Animate a scene | 2.33 | 20.13 | 22.46 |
| T24 | Test the navigator and complete its gate | 2.25 | 29.13 | 31.38 |
| T25 | Walk through the navigator with the owner | 1.83 | 31.38 | 33.21 |
| T26 | Document the navigator and close the project | 1.67 | 33.21 | 34.88 |

### All Tasks (one person)

| Task | Duration | Start | Finish | Slack (unconstrained) |
|---|---|---|---|---|
| T12 | 0.54 | 0 | 0.54 | 0 |
| T15 | 2.75 | 0.54 | 3.29 | 0 |
| T16 | 2.92 | 3.29 | 6.21 | 0 |
| T13 | 3.92 | 6.21 | 10.13 | 0.08 |
| T14 | 1.67 | 10.13 | 11.8 | 0.08 |
| T17 | 1.67 | 11.8 | 13.47 | 0.08 |
| T18 | 3.33 | 13.47 | 16.8 | 0 |
| T19 | 3.33 | 16.8 | 20.13 | 0 |
| T20 | 2.33 | 20.13 | 22.46 | 0 |
| T21 | 2.75 | 22.46 | 25.21 | 0.66 |
| T22 | 2.25 | 25.21 | 27.46 | 0.66 |
| T23 | 1.67 | 27.46 | 29.13 | 1.24 |
| T24 | 2.25 | 29.13 | 31.38 | 0 |
| T25 | 1.83 | 31.38 | 33.21 | 0 |
| T26 | 1.67 | 33.21 | 34.88 | 0 |

### Schedule Risks

- Owner reviews (T15, T16, T25) waiting longer than a day move every later task.
- T13 and T19 have the widest technical ranges; their pessimistic ends add up to 7 days to the critical path.

### Optimization Opportunities

- With one person the parallel tracks do not shorten the schedule; a second person on T15/T16 while T13/T14 run would bring the finish towards the critical path
- T20 (animation, P1) and T22/T23 (P1) can be deferred if time is short; the navigator is playable at M3

## Resource Allocation

### Team Assignments

Developer: all 15 tasks, 34.88 days. Owner: reviews in T15, T16 and T25.

### What-if Scenarios

- **Second person on the look-and-feel track**: finish near the critical path, about 20.95 working days.
- **Defer T20, T22, T23 to a later release**: saves 6.25 days of effort.

## Milestone Schedule

| Milestone | Tasks | Target (working day) | Criteria |
|---|---|---|---|
| M1 Scene data ready | T13, T14 | 11.8 | Every scene, role and item is in the validated scene data |
| M2 Design approved | T15, T16 | 6.21 | The owner has approved the scene design and accepted the figure set |
| M3 Navigator playable | T17, T18, T19, T21 | 25.21 | Every scene of every process can be opened, stepped through and entered level by level |
| M4 Feature complete | T20, T22, T23 | 29.13 | Animation, model access and the map links work |
| M5 Release | T24, T25, T26 | 34.88 | Suite passes, the owner has walked through it and signed off |

## Buffer Sizing

Project buffer 3.98 days: 1.65 × the critical path's standard deviation, widened ×1.5 because earlier actuals are not in hours.
