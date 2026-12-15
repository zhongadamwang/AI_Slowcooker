# Project Schedule — PRJ-11 Building Skills Iteration 8

## Schedule Overview

- **Calendar**: uncommitted. No start date is agreed, so the schedule counts working days from day 0. Dates are added when the start date is agreed.
- **Staffing**: one person at 100% (assumed, not confirmed); the owner decides at T12 and signs off at T15.
- **Duration with one person**: 26.58 working days, plus a 2.9-day buffer = **29.48 working days**.
- **Duration with unlimited people**: 17.56 working days (the critical path).

## Gantt Chart

The axis shows the working day number (01 is day 0 to 1). Critical-path tasks are highlighted.

```mermaid
gantt
    title PRJ-11 one-person schedule (axis = working day; calendar uncommitted)
    dateFormat X
    axisFormat %d
    section Metadata and Scripts
    T01 Extend the Metadata Schema to 1.4 :crit, t01, 0, 97632
    T02 Read Dispositions and Owners in build_metadata.py :crit, t02, 97632, 328320
    T03 Add the Backfill Preview :t03, 760320, 944352
    section Skill Instructions
    T05 Update documentation-automation for Ownership and Carry-Down :t05, 616032, 760320
    T04 Update hierarchy-management's Instructions :t04, 1272672, 1370304
    T06 Update orgmodel-update and diagram-generatecollaboration :t06, 1467936, 1539648
    section Checks, Gates and Consumers
    T07 Add the HC and HE Rules to hierarchy-validation :crit, t07, 328320, 616032
    T10 Show Dispositions and Owners in the Org Model Map :t10, 944352, 1128384
    T09 Gate S10 on HC-1, Navigator Suggestion and Lint :crit, t09, 1128384, 1272672
    T08 Update edps-compliance Scoring :t08, 1370304, 1467936
    section Acceptance Before Remediation
    T11 Acceptance Run Before Remediation :crit, t11, 1539648, 1637280
    section Model Remediation and Close
    T12 Owner Decisions on Dispositions and Ownership :crit, t12, 1637280, 1781568
    T13 Apply the Remediation to the orgModel :crit, t13, 1781568, 2127168
    T14 Recheck the orgModel and Replace the Compliance Report :crit, t14, 2127168, 2224800
    T15 Owner Review and Close :crit, t15, 2224800, 2296512
    section Buffer
    Project buffer :buf, 2296512, 2547072
```

## Critical Path

T01 → T02 → T07 → T09 → T11 → T12 → T13 → T14 → T15: 17.56 working days. See [critical-path-analysis.md](critical-path-analysis.md).

## Resource Allocation

| Order | Task | Start day | Finish day | Effort |
|---|---|---|---|---|
| 1 | T01 Extend the Metadata Schema to 1.4 | 0.0 | 1.13 | 1.13 |
| 2 | T02 Read Dispositions and Owners in build_metadata.py | 1.13 | 3.8 | 2.67 |
| 3 | T07 Add the HC and HE Rules to hierarchy-validation | 3.8 | 7.13 | 3.33 |
| 4 | T05 Update documentation-automation for Ownership and Carry-Down | 7.13 | 8.8 | 1.67 |
| 5 | T03 Add the Backfill Preview | 8.8 | 10.93 | 2.13 |
| 6 | T10 Show Dispositions and Owners in the Org Model Map | 10.93 | 13.06 | 2.13 |
| 7 | T09 Gate S10 on HC-1, Navigator Suggestion and Lint | 13.06 | 14.73 | 1.67 |
| 8 | T04 Update hierarchy-management's Instructions | 14.73 | 15.86 | 1.13 |
| 9 | T08 Update edps-compliance Scoring | 15.86 | 16.99 | 1.13 |
| 10 | T06 Update orgmodel-update and diagram-generatecollaboration | 16.99 | 17.82 | 0.83 |
| 11 | T11 Acceptance Run Before Remediation | 17.82 | 18.95 | 1.13 |
| 12 | T12 Owner Decisions on Dispositions and Ownership | 18.95 | 20.62 | 1.67 |
| 13 | T13 Apply the Remediation to the orgModel | 20.62 | 24.62 | 4.0 |
| 14 | T14 Recheck the orgModel and Replace the Compliance Report | 24.62 | 25.75 | 1.13 |
| 15 | T15 Owner Review and Close | 25.75 | 26.58 | 0.83 |

## Milestone Schedule

| Milestone | Name | Working day (one person) | Working day (unlimited) | Tasks |
|---|---|---|---|---|
| M1 | Metadata and scripts ready | 10.93 | 5.93 | T01, T02, T03 |
| M2 | Skills and checks ready | 17.82 | 8.8 | T04, T05, T06, T07, T08, T09, T10 |
| M3 | Acceptance before remediation | 18.95 | 9.93 | T11 |
| M4 | Owner decisions recorded | 20.62 | 11.6 | T12 |
| M5 | orgModel remediated and rechecked | 25.75 | 16.73 | T13, T14 |
| M6 | Owner sign-off | 26.58 | 17.56 | T15 |

See [milestone-plan.md](milestone-plan.md) for criteria.
