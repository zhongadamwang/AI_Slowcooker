# Project Schedule

## Schedule Overview
- **Project**: 09 - Building Skills Iteration 6 (PRJ-09)
- **Calendar**: **uncommitted**. Dates assume a start on 2026-12-11 (day 0); working days are Mon–Fri; public holidays and leave are **not** deducted, so the late-December holidays will push dates out by however many days are taken.
- **Planned finish**: 2027-01-07 without buffer, **2027-01-11** with buffer
- **Staffing assumption**: one person at 100% (as in the estimates)
- **Duration (one person)**: 19.08 working days + 2.53 days buffer = **21.61 working days** (about 5 weeks)
- **Critical Path Length**: 14.58 working days (unlimited parallel work)
- **Total Effort**: 19.08 person-days
- **Schedule Buffer**: 2.53 days (13.26%)

## Gantt Chart

One person, in working order. Axis = working day (Mermaid counts from 1, so axis day N is working day N−1).

```mermaid
gantt
    title PRJ-09 schedule - one person, working days from day 0
    dateFormat X
    axisFormat %j
    section Phase 1
    T01 Inventory Naming Dependencies :crit, T01, 43200, 201312
    T02 Specify the Index-Only Naming Convention :crit, T02, 201312, 287712
    section Phase 2
    T03 Update hierarchy-management for Index-Only Folders :crit, T03, 287712, 590112
    T04 Update Other Skills for the New Naming :T04, 590112, 892512
    T05 Add the Path-Length Check :T05, 892512, 978912
    section Phase 3
    T06 Extend migration-tools to Convert Older Trees :crit, T06, 978912, 1309824
    T07 Convert OrgDocument to the New Naming :crit, T07, 1309824, 1461024
    section Phase 4
    T08 End-to-End Validation :crit, T08, 1461024, 1605312
    T09 Write the Conversion Guide and Release Notes :crit, T09, 1605312, 1691712
    section Buffer
    Project buffer :buf, 1691712, 1910304
```

### Text view

```
Task                                        | Start | End   | Days | Dates                   |
T01 Inventory Naming Dependencies           |   0.0 |  1.83 | 1.83 | 2026-12-11 → 2026-12-14 |████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
T02 Specify the Index-Only Naming Conventio |  1.83 |  2.83 |  1.0 | 2026-12-14 → 2026-12-15 |░░░░██░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
T03 Update hierarchy-management for Index-O |  2.83 |  6.33 |  3.5 | 2026-12-15 → 2026-12-21 |░░░░░░░████████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
T04 Update Other Skills for the New Naming  |  6.33 |  9.83 |  3.5 | 2026-12-21 → 2026-12-24 |░░░░░░░░░░░░░░░████████░░░░░░░░░░░░░░░░░░░░░░░
T05 Add the Path-Length Check               |  9.83 | 10.83 |  1.0 | 2026-12-24 → 2026-12-25 |░░░░░░░░░░░░░░░░░░░░░░░░██░░░░░░░░░░░░░░░░░░░░
T06 Extend migration-tools to Convert Older | 10.83 | 14.66 | 3.83 | 2026-12-25 → 2026-12-31 |░░░░░░░░░░░░░░░░░░░░░░░░░░█████████░░░░░░░░░░░
T07 Convert OrgDocument to the New Naming   | 14.66 | 16.41 | 1.75 | 2026-12-31 → 2027-01-04 |░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░████░░░░░░░
T08 End-to-End Validation                   | 16.41 | 18.08 | 1.67 | 2027-01-04 → 2027-01-06 |░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░████░░
T09 Write the Conversion Guide and Release  | 18.08 | 19.08 |  1.0 | 2027-01-06 → 2027-01-07 |░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░██
```

## Critical Path Analysis

### Critical Tasks
With unlimited parallel work the critical path is **T01 → T02 → T03 → T06 → T07 → T08 → T09** (14.58 working days); these tasks have zero slack. With one person every task is on the critical chain. See [critical-path-analysis.md](critical-path-analysis.md).

| Task | Duration | ES | EF | LS | LF | Slack |
|---|---|---|---|---|---|---|
| T01 ★ | 1.83 | 0.0 | 1.83 | 0.0 | 1.83 | 0.0 |
| T02 ★ | 1.0 | 1.83 | 2.83 | 1.83 | 2.83 | 0.0 |
| T03 ★ | 3.5 | 2.83 | 6.33 | 2.83 | 6.33 | 0.0 |
| T04 | 3.5 | 6.33 | 9.83 | 6.66 | 10.16 | 0.33 |
| T05 | 1.0 | 2.83 | 3.83 | 10.91 | 11.91 | 8.08 |
| T06 ★ | 3.83 | 6.33 | 10.16 | 6.33 | 10.16 | 0.0 |
| T07 ★ | 1.75 | 10.16 | 11.91 | 10.16 | 11.91 | 0.0 |
| T08 ★ | 1.67 | 11.91 | 13.58 | 11.91 | 13.58 | 0.0 |
| T09 ★ | 1.0 | 13.58 | 14.58 | 13.58 | 14.58 | 0.0 |

★ = critical (zero slack).

### Schedule Risks
- T03 (hierarchy-management) and T06 (converter) are the largest critical tasks; a slip in either moves the finish one for one.
- T01's inventory decides the size of T04 and T07; a larger inventory than the first survey lengthens both.
- Near-critical tasks (slack ≤ 3 days): T04 (0.33).

### Optimization Opportunities
- **Second person**: finish in 14.58 working days instead of 19.08 (see what-if scenarios); not applied.
- **Scope**: T05 (path check) and T09 (guide) are P1 and could move after release; not applied.

## Resource Allocation

### Team Assignments
- **R1 (developer, 100%)**: all 9 tasks, in the order shown above: phase by phase, so that milestones close in order. Nobody is over-allocated.

### Workload Distribution
- One person is fully used for 19.08 working days. Without leveling the network would peak at 2 tasks in parallel.

### What-if Scenarios

| Scenario | Working days | Notes |
|---|---|---|
| One person (baseline) | 19.08 | No parallel work; any slip moves the finish |
| Two people | 14.58 | Second person takes T04 or T05 while the first does T06; coordination on the convention |
| Unlimited parallelism | 14.58 | Lower bound set by the critical path |
| Worst case (one person) | 33.45 | Unlikely that every task hits its worst case |

## Milestone Schedule

### Major Deliverables

| Milestone | Type | Working day (1 person) | Date | 2 people | Criterion |
|---|---|---|---|---|---|
| M1 Convention agreed | review | 2.83 | 2026-12-15 | 2.83 | Inventory complete and the naming convention reviewed by the project owner |
| M2 Skills updated | phase_completion | 10.83 | 2026-12-25 | 9.83 | All skills create and read index-only folders; path-length check in place; skill tests and integration suite pass |
| M3 Converter ready | delivery | 14.66 | 2026-12-31 | 10.16 | migration-tools previews and applies the conversion on fixtures without losing names or links |
| M4 OrgDocument converted | delivery | 16.41 | 2027-01-04 | 11.91 | Every model folder in OrgDocument is index-only and every link resolves |
| M5 Release | delivery | 19.08 | 2027-01-07 | 14.58 | SC-001 to SC-007 pass in the validation report; conversion guide and release notes written |

### Stakeholder Reviews
- **M1** (after T02): project owner reviews the inventory and the naming convention before any skill changes.
- **M4** (after T07): project owner checks the converted OrgDocument.
- **M5**: project owner accepts the validation report.

See [milestone-plan.md](milestone-plan.md) for details.

## Buffer Sizing
Project buffer = 1.28 × total standard deviation (1.32) × 1.5 widening = **2.53 working days** (80% one-sided, sized on the one-person chain where every task is critical). For the unlimited-resource critical path alone it would be 2.17 days.

---
**Generated**: 2026-12-11T00:00:00Z
