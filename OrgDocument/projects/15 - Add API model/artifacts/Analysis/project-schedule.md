# Project Schedule — PRJ-15 Add API model

## Schedule Overview

- **Calendar**: uncommitted. No start date was given, so days count from day 0 (working days).
- **Staffing**: one person (the developer, with an AI assistant); the owner reviews T01, decides any fixture change in T06, reviews T11 and signs off T12.
- **One-person duration**: 15.48 working days, plus a 2.05-day buffer (two standard deviations of the total) = 17.53 days, on the conventional PERT estimates.
- **Critical path (unconstrained)**: 9.32 days.
- **Calibrated forecast**: about 4–8 hours of work, at the recorded pace of PRJ-12 to PRJ-14 ([estimates](effort-estimates.md)).

## Gantt Chart

```mermaid
gantt
    title PRJ-15 - one person, working days from day 0 (calendar uncommitted)
    dateFormat X
    axisFormat %j
    section Phase 1 - Design
    T01 Design the API model and its checks :crit, T01, 0, 139968
    section Phase 2 - The API Model Skill
    T02 Add the API model to the alignment contract :crit, T02, 139968, 233280
    T03 Create the edps-api-generatemodel skill :crit, T03, 233280, 377568
    section Phase 3 - Alignment Checks
    T04 Check API model references in the alignment round :T04, 377568, 517536
    T05 Match operations to collaboration messages :T05, 517536, 661824
    T06 Report a missing API model :T06, 661824, 755136
    section Phase 4 - Worked Example and Integration
    T07 Add an API-only boundary to the worked example :crit, T07, 755136, 899424
    T08 Alignment fixtures for the API model :crit, T08, 899424, 992736
    T09 Gate, catalogue and integration :T09, 992736, 1086048
    section Phase 5 - Verify and Release
    T10 Tests across the skills :crit, T10, 1086048, 1179360
    T11 Review the worked API model with the owner :T11, 1179360, 1240704
    T12 Document the API model and close the project :crit, T12, 1240704, 1337472
```

## Critical Path Analysis

Critical path: T01 → T02 → T03 → T07 → T08 → T10 → T12 (9.32 days, SD 0.77).

| Task | Title | Duration | Start | Finish | Slack (unconstrained) |
|---|---|---|---|---|---|
| T01 | Design the API model and its checks | 1.62 | 0.0 | 1.62 | 0.0 |
| T02 | Add the API model to the alignment contract | 1.08 | 1.62 | 2.7 | 0.0 |
| T03 | Create the edps-api-generatemodel skill | 1.67 | 2.7 | 4.37 | 0.0 |
| T04 | Check API model references in the alignment round | 1.62 | 4.37 | 5.99 | 0.05 |
| T05 | Match operations to collaboration messages | 1.67 | 5.99 | 7.66 | 0.05 |
| T06 | Report a missing API model | 1.08 | 7.66 | 8.74 | 0.64 |
| T07 | Add an API-only boundary to the worked example | 1.67 | 8.74 | 10.41 | 0.0 |
| T08 | Alignment fixtures for the API model | 1.08 | 10.41 | 11.49 | 0.0 |
| T09 | Gate, catalogue and integration | 1.08 | 11.49 | 12.57 | 1.67 |
| T10 | Tests across the skills | 1.08 | 12.57 | 13.65 | 0.0 |
| T11 | Review the worked API model with the owner | 0.71 | 13.65 | 14.36 | 1.45 |
| T12 | Document the API model and close the project | 1.12 | 14.36 | 15.48 | 0.0 |

## Resource Allocation

One developer works the tasks in the order above; the owner's reviews (T01, T06, T11, T12) are short.

## Milestone Schedule

| Milestone | Tasks | Target (working day) |
|---|---|---|
| M1 Design approved | T01 | 1.62 |
| M2 Contract and skill | T02, T03 | 4.37 |
| M3 Alignment checks | T04, T05, T06 | 8.74 |
| M4 Proved and integrated | T07, T08, T09 | 12.57 |
| M5 Verified and signed off | T10, T11, T12 | 15.48 |
