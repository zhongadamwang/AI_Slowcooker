# Critical Path Analysis — PRJ-16

**Generated**: 2026-12-30

## Critical Path

T01 → T02 → T03 → T04 → T10 → T12 → T14: 10.73 days (SD 0.87), on the unconstrained network.

| Task | Title | Duration | Early start | Late start |
|---|---|---|---|---|
| T01 | Design the rules format and its checks | 1.62 | 0 | 0.0 |
| T02 | Add rules to the alignment contract | 1.08 | 1.62 | 1.62 |
| T03 | Create the rules extraction skill | 1.67 | 2.7 | 2.7 |
| T04 | Apply accepted rules with edps-orgmodel-update | 1.62 | 4.37 | 4.37 |
| T10 | Migrate the orgModel's rules | 2.0 | 5.99 | 5.99 |
| T12 | Fixtures and tests across the skills | 1.62 | 7.99 | 7.99 |
| T14 | Document rules and close the project | 1.12 | 9.61 | 9.61 |

## Near-Critical Tasks

| Task | Slack |
|---|---|
| T13 | 0.91 |
| T11 | 0.92 |
| T09 | 1.12 |

## Compression Options

- Start the classification (T09) right after the design (T01), since it needs only the agreed format; it is the owner's longest review.
- Write the fixtures and tests (T12) with each task, as in PRJ-15, so T12 only closes gaps.
- Settle T08's check in T01's review, so it does not reopen later.
