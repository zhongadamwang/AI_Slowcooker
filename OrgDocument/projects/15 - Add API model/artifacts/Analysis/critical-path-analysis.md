# Critical Path Analysis — PRJ-15

**Generated**: 2026-12-26

## Critical Path

T01 → T02 → T03 → T07 → T08 → T10 → T12: 9.32 days (SD 0.77), on the unconstrained network.

| Task | Title | Duration | Early start | Late start |
|---|---|---|---|---|
| T01 | Design the API model and its checks | 1.62 | 0 | 0.0 |
| T02 | Add the API model to the alignment contract | 1.08 | 1.62 | 1.62 |
| T03 | Create the edps-api-generatemodel skill | 1.67 | 2.7 | 2.7 |
| T07 | Add an API-only boundary to the worked example | 1.67 | 4.37 | 4.37 |
| T08 | Alignment fixtures for the API model | 1.08 | 6.04 | 6.04 |
| T10 | Tests across the skills | 1.08 | 7.12 | 7.12 |
| T12 | Document the API model and close the project | 1.12 | 8.2 | 8.2 |

## Near-Critical Tasks

| Task | Slack |
|---|---|
| T04 | 0.05 |
| T05 | 0.05 |
| T06 | 0.64 |
| T11 | 1.45 |

## Compression Options

- Build the worked example (T07) as soon as the skill (T03) exists, while the alignment checks are written; T08 then only derives fixtures.
- Raise any fixture affected by T06 with the owner early, in T01's review.
- Write T10's tests with each task, as in PRJ-14, so T10 only closes gaps.
