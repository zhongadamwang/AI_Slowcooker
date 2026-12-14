# Project Schedule — PRJ-10 Building Skills Iteration 7

## Schedule Overview

- **Calendar**: Calendar committed 2026-12-13: work started 2026-12-13; working days are Mon-Fri from Mon 2026-12-14, with public holidays (for example 25 Dec and 1 Jan) and leave not deducted. Finish 2027-01-22 without buffer, **2027-01-28 with buffer**.
- **Staffing**: one person at 100%, confirmed by the owner 2026-12-13.
- **Duration**: 29.82 working days of work plus a 3.63 day buffer = **33.5 working days** (about 7 weeks).
- With a second person (T04, T05 and T08 beside T06) the work could take about 18.1 days plus buffer.

## Gantt Chart

The axis shows the working-day number from the start (day 1 = first day).

```mermaid
gantt
    title PRJ-10 one-person schedule (axis = working day from start; day 1 = Mon 2026-12-14)
    dateFormat X
    axisFormat %j
    section Inventory & Target Structure
    T01 Inventory the Current Models :crit, t01, 0, 40h
    T02 Design the Target Model Structure :crit, t02, 144288, 54h
    section Model 01
    T03 Rebuild Model 01's Top Level :crit, t03, 338688, 68h
    T06 Model the Design and Visualization Child :crit, t06, 583200, 152h
    T04 Model the Initialization, Requirements, Domain and Planning Children :t04, 1130112, 128h
    T05 Model the Change, Compliance and Orchestration Children :t05, 1590624, 88h
    section Models 02 and 03
    T07 Turn Model 02 into a Pointer :crit, t07, 1907712, 27h
    T08 Model 03 as Org Model Maintenance and Viewing :t08, 2004480, 64h
    section Validation & Sign-off
    T09 Validate the Whole Model Tree :crit, t09, 2235168, 68h
    T10 Owner Walkthrough and Close :crit, t10, 2479680, 27h
    section Buffer
    Project buffer :buf, 2576448, 87h
```

## Critical Path

**Critical path**: T01 → T02 → T03 → T06 → T07 → T09 → T10 (18.15 days with unlimited people). With one person, every task is on one chain, so any slip moves the finish. See [critical-path-analysis.md](critical-path-analysis.md).

## Resource Allocation

| Order | Task | Start (day) | Finish (day) | Start date | Finish date | Slack (unlimited people) |
|---|---|---|---|---|---|---|
| 1 | T01 | 0 | 1.67 | 2026-12-14 | 2026-12-15 | 0.0 |
| 2 | T02 | 1.67 | 3.92 | 2026-12-15 | 2026-12-17 | 0.0 |
| 3 | T03 | 3.92 | 6.75 | 2026-12-17 | 2026-12-22 | 0.0 |
| 4 | T06 | 6.75 | 13.08 | 2026-12-22 | 2026-12-31 | 0.0 |
| 5 | T04 | 13.08 | 18.41 | 2026-12-31 | 2027-01-07 | 2.12 |
| 6 | T05 | 18.41 | 22.08 | 2027-01-07 | 2027-01-13 | 3.78 |
| 7 | T07 | 22.08 | 23.2 | 2027-01-13 | 2027-01-14 | 0.0 |
| 8 | T08 | 23.2 | 25.87 | 2027-01-14 | 2027-01-18 | 7.61 |
| 9 | T09 | 25.87 | 28.7 | 2027-01-18 | 2027-01-21 | 0.0 |
| 10 | T10 | 28.7 | 29.82 | 2027-01-21 | 2027-01-22 | 0.0 |

T06 is scheduled right after T03 because it is on the critical path and is the least certain task.

## Milestone Schedule

| Milestone | Name | Working day (one person) | Target date | Tasks |
|---|---|---|---|---|
| M1 | Target structure agreed | 3.92 | 2026-12-17 | T01, T02 |
| M2 | Model 01 top level rebuilt | 6.75 | 2026-12-22 | T03 |
| M3 | Model 01 complete | 22.08 | 2027-01-13 | T04, T05, T06 |
| M4 | Models 02 and 03 done | 25.87 | 2027-01-18 | T07, T08 |
| M5 | Tree validated | 28.7 | 2027-01-21 | T09 |
| M6 | Owner sign-off | 29.82 | 2027-01-22 | T10 |

See [milestone-plan.md](milestone-plan.md).
