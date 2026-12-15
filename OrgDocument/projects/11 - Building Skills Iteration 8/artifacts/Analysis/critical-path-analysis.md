# Critical Path Analysis — PRJ-11

## Critical Path

With unlimited people, the project takes 17.56 working days along T01 → T02 → T07 → T09 → T11 → T12 → T13 → T14 → T15. Combined standard deviation of the path: 1.33 days.

| Task | Duration | ES | EF | LS | LF | Slack |
|---|---|---|---|---|---|---|
| T01 | 1.13 | 0 | 1.13 | 0.0 | 1.13 | 0.0 |
| T02 | 2.67 | 1.13 | 3.8 | 1.13 | 3.8 | 0.0 |
| T03 | 2.13 | 3.8 | 5.93 | 6.67 | 8.8 | 2.87 |
| T04 | 1.13 | 1.13 | 2.26 | 7.67 | 8.8 | 6.54 |
| T05 | 1.67 | 1.13 | 2.8 | 6.3 | 7.97 | 5.17 |
| T06 | 0.83 | 2.8 | 3.63 | 7.97 | 8.8 | 5.17 |
| T07 | 3.33 | 3.8 | 7.13 | 3.8 | 7.13 | 0.0 |
| T08 | 1.13 | 7.13 | 8.26 | 7.67 | 8.8 | 0.54 |
| T09 | 1.67 | 7.13 | 8.8 | 7.13 | 8.8 | 0.0 |
| T10 | 2.13 | 3.8 | 5.93 | 6.67 | 8.8 | 2.87 |
| T11 | 1.13 | 8.8 | 9.93 | 8.8 | 9.93 | 0.0 |
| T12 | 1.67 | 9.93 | 11.6 | 9.93 | 11.6 | 0.0 |
| T13 | 4.0 | 11.6 | 15.6 | 11.6 | 15.6 | 0.0 |
| T14 | 1.13 | 15.6 | 16.73 | 15.6 | 16.73 | 0.0 |
| T15 | 0.83 | 16.73 | 17.56 | 16.73 | 17.56 | 0.0 |

## Near-Critical Tasks

T08 (slack 0.54)

## With One Person

With one person, every task is done one after another, so the whole 26.58 days is one chain and any slip moves the finish. The buffer (2.9 days) is sized for that.

## Compression Options (not applied)

- **A second person from M1**: run T04–T06, T09 and T10 beside T07–T08; duration falls towards 17.56 days plus coordination.
- **Decide early**: holding T12's owner decisions sooner (from the backfill preview after T03) would let T13 start right after T11.
- **Reduce scope**: drop the could items, or move the org model map change (T10, should) to a later project.
