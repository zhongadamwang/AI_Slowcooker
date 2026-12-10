# Project Schedule

## Schedule Overview
- **Project**: 08 - Building Network diagram graph (PRJ-08)
- **Calendar**: starts **2026-12-10** (day 0). Working days are Mon–Fri; public holidays and leave are **not** deducted, so the late-December holidays will push dates out by however many days are taken.
- **Planned finish**: 2027-02-09 without buffer, **2027-02-15** with buffer
- **Staffing assumption**: one person at 100% (as in the estimates)
- **Duration (one person)**: 43.38 working days + 4.09 days buffer = **47.47 working days** (about 10 weeks)
- **Critical Path Length**: 28.34 working days (unlimited parallel work)
- **Total Effort**: 43.38 person-days
- **Schedule Buffer**: 4.09 days (9.43%)

## Gantt Chart

One person, in working order. Axis = working day (Mermaid counts from 1, so axis day N is working day N−1).

```mermaid
gantt
    title PRJ-08 schedule - one person, working days from 2026-12-10
    dateFormat X
    axisFormat %j
    section Phase 1
    T01 Resolve Remaining Open Questions :T01, 43200, 139968
    T02 Extend hierarchy-metadata.json Schema (v1.3) :crit, T02, 139968, 226368
    T03 Add Build/Refresh Operation to hierarchy-management :crit, T03, 226368, 673056
    T05 Generate Metadata for Existing orgModel Processes :crit, T05, 673056, 887328
    T04 Update Related Skills for Schema 1.3 :T04, 887328, 1175040
    section Phase 2
    T06 Design the Map Data Format :T06, 1175040, 1319328
    T08 Design the Map Interaction and Look :T08, 1319328, 1664928
    T07 Build the Map Data Builder :crit, T07, 1664928, 1952640
    section Phase 3
    T10 Build the Relationship View :crit, T10, 1952640, 2380320
    T09 Build Page Shell and Hierarchy View :T09, 2380320, 2574720
    T11 Build Focus and Exploration :crit, T11, 2574720, 2929824
    T12 Build Entity Properties and Cross-Boundary Highlighting :crit, T12, 2929824, 3124224
    T13 Polish the Game-like Feel and Ease of Use :crit, T13, 3124224, 3366144
    section Phase 4
    T14 Make Map Updates Routine :T14, 3366144, 3510432
    T15 End-to-End Validation :crit, T15, 3510432, 3704832
    T16 Write User and Maintainer Guide :T16, 3704832, 3791232
    section Buffer
    Project buffer :buf, 3791232, 4144608
```

### Text view

```
Task                                        | Start | End   | Days | Dates                   |
T01 Resolve Remaining Open Questions        |   0.0 |  1.12 | 1.12 | 2026-12-10 → 2026-12-11 |█░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
T02 Extend hierarchy-metadata.json Schema ( |  1.12 |  2.12 |  1.0 | 2026-12-11 → 2026-12-14 |░█░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
T03 Add Build/Refresh Operation to hierarch |  2.12 |  7.29 | 5.17 | 2026-12-14 → 2026-12-21 |░░█████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
T05 Generate Metadata for Existing orgModel |  7.29 |  9.77 | 2.48 | 2026-12-21 → 2026-12-23 |░░░░░░░░███░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
T04 Update Related Skills for Schema 1.3    |  9.77 |  13.1 | 3.33 | 2026-12-23 → 2026-12-29 |░░░░░░░░░░████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
T06 Design the Map Data Format              |  13.1 | 14.77 | 1.67 | 2026-12-29 → 2026-12-30 |░░░░░░░░░░░░░░██░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
T08 Design the Map Interaction and Look     | 14.77 | 18.77 |  4.0 | 2026-12-30 → 2027-01-05 |░░░░░░░░░░░░░░░░████░░░░░░░░░░░░░░░░░░░░░░░░░░
T07 Build the Map Data Builder              | 18.77 |  22.1 | 3.33 | 2027-01-05 → 2027-01-11 |░░░░░░░░░░░░░░░░░░░░████░░░░░░░░░░░░░░░░░░░░░░
T10 Build the Relationship View             |  22.1 | 27.05 | 4.95 | 2027-01-11 → 2027-01-18 |░░░░░░░░░░░░░░░░░░░░░░░█████░░░░░░░░░░░░░░░░░░
T09 Build Page Shell and Hierarchy View     | 27.05 |  29.3 | 2.25 | 2027-01-18 → 2027-01-20 |░░░░░░░░░░░░░░░░░░░░░░░░░░░░░██░░░░░░░░░░░░░░░
T11 Build Focus and Exploration             |  29.3 | 33.41 | 4.11 | 2027-01-20 → 2027-01-26 |░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░████░░░░░░░░░░░
T12 Build Entity Properties and Cross-Bound | 33.41 | 35.66 | 2.25 | 2027-01-26 → 2027-01-28 |░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░██░░░░░░░░░
T13 Polish the Game-like Feel and Ease of U | 35.66 | 38.46 |  2.8 | 2027-01-28 → 2027-02-02 |░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░███░░░░░
T14 Make Map Updates Routine                | 38.46 | 40.13 | 1.67 | 2027-02-02 → 2027-02-04 |░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░██░░░
T15 End-to-End Validation                   | 40.13 | 42.38 | 2.25 | 2027-02-04 → 2027-02-08 |░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░██░
T16 Write User and Maintainer Guide         | 42.38 | 43.38 |  1.0 | 2027-02-08 → 2027-02-09 |░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░█
```

## Critical Path Analysis

### Critical Tasks
With unlimited parallel work the critical path is **T02 → T03 → T05 → T07 → T10 → T11 → T12 → T13 → T15** (28.34 working days); these tasks have zero slack. With one person every task is on the critical chain. See [critical-path-analysis.md](critical-path-analysis.md).

| Task | Duration | ES | EF | LS | LF | Slack |
|---|---|---|---|---|---|---|
| T01 | 1.12 | 0.0 | 1.12 | 5.86 | 6.98 | 5.86 |
| T02 ★ | 1.0 | 0.0 | 1.0 | 0.0 | 1.0 | 0.0 |
| T03 ★ | 5.17 | 1.0 | 6.17 | 1.0 | 6.17 | 0.0 |
| T04 | 3.33 | 6.17 | 9.5 | 21.09 | 24.42 | 14.92 |
| T05 ★ | 2.48 | 6.17 | 8.65 | 6.17 | 8.65 | 0.0 |
| T06 | 1.67 | 1.12 | 2.79 | 6.98 | 8.65 | 5.86 |
| T07 ★ | 3.33 | 8.65 | 11.98 | 8.65 | 11.98 | 0.0 |
| T08 | 4.0 | 1.12 | 5.12 | 7.98 | 11.98 | 6.86 |
| T09 | 2.25 | 11.98 | 14.23 | 14.68 | 16.93 | 2.7 |
| T10 ★ | 4.95 | 11.98 | 16.93 | 11.98 | 16.93 | 0.0 |
| T11 ★ | 4.11 | 16.93 | 21.04 | 16.93 | 21.04 | 0.0 |
| T12 ★ | 2.25 | 21.04 | 23.29 | 21.04 | 23.29 | 0.0 |
| T13 ★ | 2.8 | 23.29 | 26.09 | 23.29 | 26.09 | 0.0 |
| T14 | 1.67 | 14.23 | 15.9 | 24.42 | 26.09 | 10.19 |
| T15 ★ | 2.25 | 26.09 | 28.34 | 26.09 | 28.34 | 0.0 |
| T16 | 1.0 | 15.9 | 16.9 | 27.34 | 28.34 | 11.44 |

★ = critical (zero slack).

### Schedule Risks
- T03 (Mermaid parsing) and T10 (layout) are the largest critical tasks; a slip in either moves the finish one for one.
- T01 decisions gate T06, T08 and so the whole page track; if they slip, Phase 2 starts late.
- Near-critical tasks (slack ≤ 3 days): T09 (2.7).

### Optimization Opportunities
- **Second person**: finish in 28.34 working days instead of 43.38 (see what-if scenarios); not applied.
- **Scope**: T13 (polish) and T16 (guide) are lower priority and could move after release; not applied.

## Resource Allocation

### Team Assignments
- **R1 (developer, 100%)**: all 16 tasks, in the order shown above: phase by phase, T01 first because its decisions gate the design work, and critical tasks before tasks with slack. Nobody is over-allocated.

### Workload Distribution
- One person is fully used for 43.38 working days. Without leveling the network would peak at 3 tasks in parallel.

### What-if Scenarios

| Scenario | Working days | Notes |
|---|---|---|
| One person (baseline) | 43.38 | No parallel work; any slip moves the finish |
| Two people | 28.34 | Coordination on shared decisions (T01, T06, T08) |
| Unlimited parallelism | 28.34 | Lower bound set by the critical path |
| Worst case (one person) | 77.35 | Unlikely that every task hits its worst case |

## Milestone Schedule

### Major Deliverables

| Milestone | Type | Working day (1 person) | Date | 2 people | Criterion |
|---|---|---|---|---|---|
| M1 Open questions settled | review | 1.12 | 2026-12-11 | 1.12 | OQ-2 to OQ-5 answered and recorded in design-decisions.md; quality checks agreed |
| M2 Metadata foundation ready | phase_completion | 13.1 | 2026-12-29 | 10.12 | Every orgModel process has a schema 1.3 hierarchy-metadata.json; related skills updated; integration-testing passes |
| M3 Map design approved | approval | 18.77 | 2027-01-05 | 6.79 | Map data format documented; mockup walked through and feedback decided |
| M4 Map data available | delivery | 22.1 | 2027-01-11 | 11.98 | Builder produces a valid map data file from the real orgModel |
| M5 Map explorable end to end | delivery | 35.66 | 2027-01-28 | 23.29 | Tree, relationship view, focus, entity properties and cross-boundary highlighting work on real data |
| M6 Release | delivery | 43.38 | 2027-02-09 | 28.34 | All success criteria SC-001 to SC-008 pass in the validation report; update step and guide delivered |

### Stakeholder Reviews
- **M1** (after T01): project owner confirms the answers to OQ-2 to OQ-5.
- **M3** (after T08): project owner walks through the clickable mockup and approves the design.
- **M6**: project owner accepts the validation report.

See [milestone-plan.md](milestone-plan.md) for details.

## Buffer Sizing
Project buffer = 1.28 × total standard deviation (2.13) × 1.5 widening = **4.09 working days** (80% one-sided, sized on the one-person chain where every task is critical). For the unlimited-resource critical path alone it would be 3.43 days.

---
**Generated**: 2026-12-10T00:00:00Z
