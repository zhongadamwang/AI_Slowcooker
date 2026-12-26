# Critical Path Analysis — PRJ-14

**Generated**: 2026-12-25

## Critical Path

T01 → T02 → T03 → T05 → T09 → T10 → T12: 11.5 days (SD 0.98), on the unconstrained network.

| Task | Title | Duration | Early start | Late start |
|---|---|---|---|---|
| T01 | Design the lifecycle notation and the checks | 1.62 | 0 | 0.0 |
| T02 | Read and check lifecycles | 2.17 | 1.62 | 1.62 |
| T03 | Compare lifecycles with the messages | 1.67 | 3.79 | 3.79 |
| T05 | Propose draft lifecycles | 1.67 | 5.46 | 5.46 |
| T09 | Write and check this organization's lifecycles | 2.17 | 7.13 | 7.13 |
| T10 | Tests across the skills | 1.08 | 9.3 | 9.3 |
| T12 | Document the lifecycles and close the project | 1.12 | 10.38 | 10.38 |

## Near-Critical Tasks

| Task | Slack |
|---|---|
| T11 | 0.37 |
| T04 | 0.59 |
| T07 | 1.09 |

## Compression Options

- Run T08 (confirming this organization's entities) as soon as T04 lists them, while T05 is built; the owner's answer is then ready for T09.
- Start T06 (existing skills keep lifecycles) right after T02; it needs only the reader.
- Write T10's tests with each task, as in PRJ-13, so T10 only closes gaps.
