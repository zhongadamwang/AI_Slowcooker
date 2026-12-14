# Critical Path Analysis — PRJ-10

## Critical Path

T01 → T02 → T03 → T06 → T07 → T09 → T10: **18.15 days** with unlimited people (forward and backward pass over the task network, durations = PERT expected days).
Standard deviation along the path: 1.37 days.

| Task | ES | EF | LS | LF | Slack |
|---|---|---|---|---|---|
| T01 | 0 | 1.67 | 0.0 | 1.67 | 0.0 |
| T02 | 1.67 | 3.92 | 1.67 | 3.92 | 0.0 |
| T03 | 3.92 | 6.75 | 3.92 | 6.75 | 0.0 |
| T04 | 6.75 | 12.08 | 8.87 | 14.2 | 2.12 |
| T05 | 6.75 | 10.42 | 10.53 | 14.2 | 3.78 |
| T06 | 6.75 | 13.08 | 6.75 | 13.08 | 0.0 |
| T07 | 13.08 | 14.2 | 13.08 | 14.2 | 0.0 |
| T08 | 3.92 | 6.59 | 11.53 | 14.2 | 7.61 |
| T09 | 14.2 | 17.03 | 14.2 | 17.03 | 0.0 |
| T10 | 17.03 | 18.15 | 17.03 | 18.15 | 0.0 |

## Near-Critical Tasks

- None within 2 days

## With One Person

One person does every task in sequence (T01 → T02 → T03 → T06 → T04 → T05 → T07 → T08 → T09 → T10), so the duration is the total effort, 29.82 days. Every slip moves the finish date.

## Compression Options (not applied)

- **A second modeler** on T04, T05 and T08 while T06 runs: about 11.7 days shorter. Costs coordination on overlapping content.
- **Reduce depth in Design and Visualization (T06)**: fewer children means less work, but only if the depth rule allows it (R-016).
- **Split the walkthrough**: an early map review at M2 reduces late rework in T10; it does not shorten the plan.
