# Project Schedule — PRJ-14 Add state machine

## Schedule Overview

- **Calendar**: uncommitted. No start date was given, so days count from day 0 (working days).
- **Staffing**: one person (the developer, with an AI assistant); the owner reviews T01, confirms the entity list in T08, reviews T11 and signs off T12.
- **One-person duration**: 16.07 working days, plus a 2.26-day buffer (two standard deviations of the total) = 18.33 days, on the conventional PERT estimates.
- **Critical path (unconstrained)**: 11.5 days.
- **Calibrated forecast**: about 5–10 hours of work, at PRJ-12's and PRJ-13's recorded pace ([estimates](effort-estimates.md)).

## Gantt Chart

```mermaid
gantt
    title PRJ-14 - one person, working days from day 0 (calendar uncommitted)
    dateFormat X
    axisFormat %j
    section Phase 1 - Design
    T01 Design the lifecycle notation and the checks :crit, T01, 0, 139968
    section Phase 2 - The Lifecycle Skill
    T02 Read and check lifecycles :crit, T02, 139968, 327456
    T03 Compare lifecycles with the messages :crit, T03, 327456, 471744
    T04 Find the entities that need a lifecycle :T04, 471744, 565056
    T05 Propose draft lifecycles :crit, T05, 565056, 709344
    section Phase 3 - Integration
    T06 Existing skills keep lifecycles and run the check :T06, 709344, 802656
    T07 Gate, catalogue and suite for the new skill :T07, 802656, 895968
    section Phase 4 - This Organization's Lifecycles
    T08 Confirm which of this organization's entities need a lifecycle :T08, 895968, 949536
    T09 Write and check this organization's lifecycles :crit, T09, 949536, 1137024
    section Phase 5 - Verify and Release
    T10 Tests across the skills :crit, T10, 1137024, 1230336
    T11 Review the lifecycles with the owner :T11, 1230336, 1291680
    T12 Document the lifecycles and close the project :crit, T12, 1291680, 1388448
```

## Critical Path Analysis

Critical path: T01 → T02 → T03 → T05 → T09 → T10 → T12 (11.5 days, SD 0.98).

| Task | Title | Duration | Start | Finish | Slack (unconstrained) |
|---|---|---|---|---|---|
| T01 | Design the lifecycle notation and the checks | 1.62 | 0.0 | 1.62 | 0.0 |
| T02 | Read and check lifecycles | 2.17 | 1.62 | 3.79 | 0.0 |
| T03 | Compare lifecycles with the messages | 1.67 | 3.79 | 5.46 | 0.0 |
| T04 | Find the entities that need a lifecycle | 1.08 | 5.46 | 6.54 | 0.59 |
| T05 | Propose draft lifecycles | 1.67 | 6.54 | 8.21 | 0.0 |
| T06 | Existing skills keep lifecycles and run the check | 1.08 | 8.21 | 9.29 | 2.26 |
| T07 | Gate, catalogue and suite for the new skill | 1.08 | 9.29 | 10.37 | 1.09 |
| T08 | Confirm which of this organization's entities need a lifecycle | 0.62 | 10.37 | 10.99 | 1.64 |
| T09 | Write and check this organization's lifecycles | 2.17 | 10.99 | 13.16 | 0.0 |
| T10 | Tests across the skills | 1.08 | 13.16 | 14.24 | 0.0 |
| T11 | Review the lifecycles with the owner | 0.71 | 14.24 | 14.95 | 0.37 |
| T12 | Document the lifecycles and close the project | 1.12 | 14.95 | 16.07 | 0.0 |

## Resource Allocation

One developer works the tasks in the order above; the owner's reviews (T01, T08, T11, T12) are short; T01, T11 and T12 fall on the critical path.

## Milestone Schedule

| Milestone | Tasks | Target (working day) |
|---|---|---|
| M1 Design approved | T01 | 1.62 |
| M2 Lifecycle skill works | T02, T03, T04, T05 | 8.21 |
| M3 Integrated | T06, T07 | 10.37 |
| M4 This organization's lifecycles | T08, T09 | 13.16 |
| M5 Verified and signed off | T10, T11, T12 | 16.07 |
