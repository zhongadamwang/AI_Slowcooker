# Task Tracking - Add API model

**Project**: 15 - Add API model
**Last Updated**: 2026-12-26
**Total Tasks**: 12
**Completed**: 12
**In Progress**: 0
**Not Started**: 0
**Blocked**: 0

## Task List

| Task | Title | Phase | Priority | Status | Depends On |
|---|---|---|---|---|---|
| [T01](T01-api-model-design.md) | Design the API model and its checks | 1 | P0 | Complete | — |
| [T02](T02-alignment-contract.md) | Add the API model to the alignment contract | 2 | P0 | Complete | T01 |
| [T03](T03-api-skill.md) | Create the edps-api-generatemodel skill | 2 | P0 | Complete | T02 |
| [T04](T04-validate-references.md) | Check API model references in the alignment round | 3 | P0 | Complete | T02 |
| [T05](T05-match-messages.md) | Match operations to collaboration messages | 3 | P0 | Complete | T04 |
| [T06](T06-missing-api-model.md) | Report a missing API model | 3 | P1 | Complete | T04 |
| [T07](T07-worked-example.md) | Add an API-only boundary to the worked example | 4 | P0 | Complete | T03 |
| [T08](T08-fixtures.md) | Alignment fixtures for the API model | 4 | P0 | Complete | T05, T06, T07 |
| [T09](T09-gate-and-catalogue.md) | Gate, catalogue and integration | 4 | P1 | Complete | T03, T04 |
| [T10](T10-tests.md) | Tests across the skills | 5 | P0 | Complete | T08, T09 |
| [T11](T11-owner-review.md) | Review the worked API model with the owner | 5 | P1 | Complete | T07 |
| [T12](T12-docs-and-closeout.md) | Document the API model and close the project | 5 | P0 | Complete | T09, T10, T11 |

## Progress Against Schedule
Schedule set 2026-12-26 ([schedule](../artifacts/Analysis/project-schedule.md)), calendar uncommitted: 15.48 working days for one person on the PERT estimates, plus a 2.05-day buffer. At the recorded pace of PRJ-12 to PRJ-14, about 4–8 hours.

| Date | Task | Estimate (person-days) | Actual |
|---|---|---|---|

| 2026-12-26 | T01 | 1.62 | about 20 minutes, plus the owner's review |
| 2026-12-26 | T02 | 1.08 | about 10 minutes |
| 2026-12-26 | T03 | 1.67 | about 25 minutes, including the starter catalogue entry |
| 2026-12-26 | T04 | 1.62 | about 30 minutes, with T05 and T06 (one check function) |
| 2026-12-26 | T05 | 1.67 | with T04 |
| 2026-12-26 | T06 | 1.08 | with T04, plus updating the scheduler fixture |
| 2026-12-26 | T07 | 1.67 | about 15 minutes |
| 2026-12-26 | T08 | 1.08 | about 15 minutes |
| 2026-12-26 | T09 | 1.08 | about 10 minutes |
| 2026-12-26 | T10 | 1.08 | about 10 minutes |
| 2026-12-27 | T11 | 0.71 | the owner's review |
| 2026-12-27 | T12 | 1.12 | about 15 minutes |

## Blockers
- None
