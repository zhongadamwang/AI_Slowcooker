# Task Tracking - Add state machine

**Project**: 14 - Add state machine
**Last Updated**: 2026-12-26
**Total Tasks**: 12
**Completed**: 12
**In Progress**: 0
**Not Started**: 0
**Blocked**: 0

## Task List

| Task | Title | Phase | Priority | Status | Depends On |
|---|---|---|---|---|---|
| [T01](T01-lifecycle-design.md) | Design the lifecycle notation and the checks | 1 | P0 | Complete | — |
| [T02](T02-read-and-check.md) | Read and check lifecycles | 2 | P0 | Complete | T01 |
| [T03](T03-message-checks.md) | Compare lifecycles with the messages | 2 | P0 | Complete | T02 |
| [T04](T04-which-entities.md) | Find the entities that need a lifecycle | 2 | P1 | Complete | T02 |
| [T05](T05-propose-lifecycles.md) | Propose draft lifecycles | 2 | P1 | Complete | T03, T04 |
| [T06](T06-keep-lifecycles.md) | Existing skills keep lifecycles and run the check | 3 | P1 | Complete | T02 |
| [T07](T07-gate-and-catalogue.md) | Gate, catalogue and suite for the new skill | 3 | P1 | Complete | T03, T04, T05 |
| [T08](T08-confirm-entities.md) | Confirm which of this organization's entities need a lifecycle | 4 | P0 | Complete | T04 |
| [T09](T09-write-lifecycles.md) | Write and check this organization's lifecycles | 4 | P0 | Complete | T05, T06, T08 |
| [T10](T10-tests.md) | Tests across the skills | 5 | P0 | Complete | T06, T07, T09 |
| [T11](T11-owner-review.md) | Review the lifecycles with the owner | 5 | P1 | Complete | T09 |
| [T12](T12-docs-and-closeout.md) | Document the lifecycles and close the project | 5 | P0 | Complete | T07, T10, T11 |

## Progress Against Schedule
Schedule set 2026-12-25 ([schedule](../artifacts/Analysis/project-schedule.md)), calendar uncommitted: 16.07 working days for one person on the PERT estimates, plus a 2.26-day buffer. At the recorded pace of PRJ-12 and PRJ-13, about 5–10 hours.

| Date | Task | Estimate (person-days) | Actual |
|---|---|---|---|
| 2026-12-25 | T01 | 1.62 | about 30 minutes |
| 2026-12-25 | T02 | 2.17 | about 30 minutes, including the catalogue entry and starter gate |
| 2026-12-26 | T03 | 1.67 | about 25 minutes, with T04 (one script) |
| 2026-12-26 | T04 | 1.08 | with T03 |
| 2026-12-26 | T05 | 1.67 | about 20 minutes |
| 2026-12-26 | T06 | 1.08 | about 30 minutes, including moving lifecycles in place_classes.py |
| 2026-12-26 | T07 | 1.08 | about 10 minutes |
| 2026-12-26 | T08 | 0.62 | about 10 minutes, plus the owner's decision |
| 2026-12-26 | T09 | 2.17 | about 35 minutes, plus the owner's answers |
| 2026-12-26 | T10 | 1.67 | about 10 minutes |
| 2026-12-26 | T11 | 0.71 | the owner's review |
| 2026-12-26 | T12 | 1.08 | about 25 minutes |

## Blockers
- None
