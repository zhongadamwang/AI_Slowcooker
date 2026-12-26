# Project Schedule — PRJ-13 Split map and navigator to depth

## Schedule Overview

- **Calendar**: uncommitted. No start date was given, so days count from day 0 (working days).
- **Staffing**: one person (the developer, with an AI assistant); the owner reviews T01 and T14 and signs off T15.
- **One-person duration**: 27.71 working days, plus a 3.37-day buffer (two standard deviations of the total) = 31.08 days, on the conventional PERT estimates.
- **Critical path (unconstrained)**: 15.09 days.
- **Calibrated forecast**: about 8–17 hours of work, at PRJ-12's recorded pace ([estimates](effort-estimates.md)).

## Gantt Chart

```mermaid
gantt
    title PRJ-13 - one person, working days from day 0 (calendar uncommitted)
    dateFormat X
    axisFormat %j
    section Phase 1 - Design
    T01 Design the per-level pages and the Model navigation folder :crit, T01, 0, 187488
    section Phase 2 - Per-Level Data and Build
    T02 Build map data for one level :crit, T02, 187488, 425088
    T03 Build scene data for one level :T03, 425088, 612576
    T04 Write the shared files once :T04, 612576, 713664
    T05 Build only the pages whose inputs changed :T05, 713664, 951264
    section Phase 3 - The Pages
    T06 Map page for one level :crit, T06, 951264, 1238976
    T07 Navigator page for one level :T07, 1238976, 1476576
    T08 Organization-level pages at the root :crit, T08, 1476576, 1620864
    section Phase 4 - Integration
    T09 edps-orgmodel-update runs the incremental build :T09, 1620864, 1667520
    T10 Link each model folder to its pages :T10, 1667520, 1760832
    T11 Build this organization's pages and retire the root pages :T11, 1760832, 1854144
    section Phase 5 - Verify and Release
    T12 Tests and gates for the per-level pages :crit, T12, 1854144, 2048544
    T13 Measure the rebuild cost against a full rebuild :T13, 2048544, 2141856
    T14 Walk through the per-level pages with the owner :crit, T14, 2141856, 2249856
    T15 Document the per-level pages and close the project :crit, T15, 2249856, 2394144
```

## Critical Path Analysis

Critical path: T01 → T02 → T06 → T08 → T12 → T14 → T15 (15.09 days, SD 1.27).

| Task | Title | Duration | Start | Finish | Slack (unconstrained) |
|---|---|---|---|---|---|
| T01 | Design the per-level pages and the Model navigation folder | 2.17 | 0.0 | 2.17 | 0.0 |
| T02 | Build map data for one level | 2.75 | 2.17 | 4.92 | 0.0 |
| T03 | Build scene data for one level | 2.17 | 4.92 | 7.09 | 1.16 |
| T04 | Write the shared files once | 1.17 | 7.09 | 8.26 | 1.58 |
| T05 | Build only the pages whose inputs changed | 2.75 | 8.26 | 11.01 | 2.25 |
| T06 | Map page for one level | 3.33 | 11.01 | 14.34 | 0.0 |
| T07 | Navigator page for one level | 2.75 | 14.34 | 17.09 | 1.16 |
| T08 | Organization-level pages at the root | 1.67 | 17.09 | 18.76 | 0.0 |
| T09 | edps-orgmodel-update runs the incremental build | 0.54 | 18.76 | 19.3 | 5.21 |
| T10 | Link each model folder to its pages | 1.08 | 19.3 | 20.38 | 10.17 |
| T11 | Build this organization's pages and retire the root pages | 1.08 | 20.38 | 21.46 | 1.17 |
| T12 | Tests and gates for the per-level pages | 2.25 | 21.46 | 23.71 | 0.0 |
| T13 | Measure the rebuild cost against a full rebuild | 1.08 | 23.71 | 24.79 | 4.67 |
| T14 | Walk through the per-level pages with the owner | 1.25 | 24.79 | 26.04 | 0.0 |
| T15 | Document the per-level pages and close the project | 1.67 | 26.04 | 27.71 | 0.0 |

## Resource Allocation

One developer works the tasks in the order above; the owner's reviews (T01, T14, T15) are short and fall on the critical path.

## Milestone Schedule

| Milestone | Tasks | Target (working day) |
|---|---|---|
| M1 Design approved | T01 | 2.17 |
| M2 Per-level build works | T02, T03, T04, T05 | 11.01 |
| M3 Pages linked | T06, T07, T08 | 18.76 |
| M4 Integrated and moved | T09, T10, T11 | 21.46 |
| M5 Verified and signed off | T12, T13, T14, T15 | 27.71 |
