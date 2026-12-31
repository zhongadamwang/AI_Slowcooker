# Project Schedule — PRJ-16 Extract rules

## Schedule Overview

- **Calendar**: uncommitted. No start date was given, so days count from day 0 (working days).
- **Staffing**: one person (the developer, with an AI assistant); the owner approves T01, decides the doubtful statements in T09, reviews T13 and signs off T14.
- **One-person duration**: 20.14 working days, plus a 2.49-day buffer (two standard deviations of the total) = 22.63 days, on the conventional PERT estimates.
- **Critical path (unconstrained)**: 10.73 days.
- **Calibrated forecast**: about 3–9 hours of work, at the recorded pace of PRJ-12 to PRJ-15 ([estimates](effort-estimates.md)).

## Gantt Chart

```mermaid
gantt
    title PRJ-16 - one person, working days from day 0 (calendar uncommitted)
    dateFormat X
    axisFormat %j
    section Phase 1 - Design
    T01 Design the rules format and its checks :crit, T01, 0, 139968
    section Phase 2 - Rules Format and Skill
    T02 Add rules to the alignment contract :crit, T02, 139968, 233280
    T03 Create the rules extraction skill :crit, T03, 233280, 377568
    T04 Apply accepted rules with edps-orgmodel-update :crit, T04, 377568, 517536
    section Phase 3 - Citations and Checks
    T05 Check rules in the alignment round :T05, 517536, 657504
    T06 Cite rules from use-case scripts and API errors :T06, 657504, 801792
    T07 Let lifecycle transitions cite rules :T07, 801792, 848448
    T08 Make source references trace-only and state the context rule :T08, 848448, 988416
    section Phase 4 - Migration and Integration
    T09 Classify the orgModel's existing rules with the owner :T09, 988416, 1175904
    T10 Migrate the orgModel's rules :crit, T10, 1175904, 1348704
    T11 Gate, catalogue and integration :T11, 1348704, 1442016
    section Phase 5 - Verify and Release
    T12 Fixtures and tests across the skills :crit, T12, 1442016, 1581984
    T13 Review the migrated rules with the owner :T13, 1581984, 1643328
    T14 Document rules and close the project :crit, T14, 1643328, 1740096
```

## Critical Path Analysis

Critical path: T01 → T02 → T03 → T04 → T10 → T12 → T14 (10.73 days, SD 0.87).

| Task | Title | Duration | Start | Finish | Slack (unconstrained) |
|---|---|---|---|---|---|
| T01 | Design the rules format and its checks | 1.62 | 0.0 | 1.62 | 0.0 |
| T02 | Add rules to the alignment contract | 1.08 | 1.62 | 2.7 | 0.0 |
| T03 | Create the rules extraction skill | 1.67 | 2.7 | 4.37 | 0.0 |
| T04 | Apply accepted rules with edps-orgmodel-update | 1.62 | 4.37 | 5.99 | 0.0 |
| T05 | Check rules in the alignment round | 1.62 | 5.99 | 7.61 | 1.67 |
| T06 | Cite rules from use-case scripts and API errors | 1.67 | 7.61 | 9.28 | 2.0 |
| T07 | Let lifecycle transitions cite rules | 0.54 | 9.28 | 9.82 | 3.13 |
| T08 | Make source references trace-only and state the context rule | 1.62 | 9.82 | 11.44 | 3.67 |
| T09 | Classify the orgModel's existing rules with the owner | 2.17 | 11.44 | 13.61 | 1.12 |
| T10 | Migrate the orgModel's rules | 2.0 | 13.61 | 15.61 | 0.0 |
| T11 | Gate, catalogue and integration | 1.08 | 15.61 | 16.69 | 0.92 |
| T12 | Fixtures and tests across the skills | 1.62 | 16.69 | 18.31 | 0.0 |
| T13 | Review the migrated rules with the owner | 0.71 | 18.31 | 19.02 | 0.91 |
| T14 | Document rules and close the project | 1.12 | 19.02 | 20.14 | 0.0 |

## Resource Allocation

One developer works the tasks in the order above; the owner's reviews (T01, T09, T13, T14) are short except the classification in T09.

## Milestone Schedule

| Milestone | Tasks | Target (working day) |
|---|---|---|
| M1 Design approved | T01 | 1.62 |
| M2 Format, skill and writer | T02, T03, T04 | 5.99 |
| M3 Checks and citations | T05, T06, T07, T08 | 11.44 |
| M4 Migrated and integrated | T09, T10, T11 | 16.69 |
| M5 Verified and signed off | T12, T13, T14 | 20.14 |
