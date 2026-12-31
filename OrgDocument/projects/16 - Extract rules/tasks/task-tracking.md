# Task Tracking - Extract rules

**Project**: 16 - Extract rules
**Last Updated**: 2026-12-31
**Total Tasks**: 14
**Completed**: 14
**In Progress**: 0
**Not Started**: 0
**Blocked**: 0

## Task List

| Task | Title | Phase | Priority | Status | Depends On |
|---|---|---|---|---|---|
| [T01](T01-rules-design.md) | Design the rules format and its checks | 1 | P0 | Complete | — |
| [T02](T02-alignment-contract.md) | Add rules to the alignment contract | 2 | P0 | Complete | T01 |
| [T03](T03-rules-skill.md) | Create the rules extraction skill | 2 | P0 | Complete | T02 |
| [T04](T04-orgmodel-apply.md) | Apply accepted rules with edps-orgmodel-update | 2 | P0 | Complete | T03 |
| [T05](T05-check-rules.md) | Check rules in the alignment round | 3 | P0 | Complete | T02 |
| [T06](T06-cite-rules.md) | Cite rules from use-case scripts and API errors | 3 | P0 | Complete | T05 |
| [T07](T07-lifecycle-citations.md) | Let lifecycle transitions cite rules | 3 | P2 | Complete | T05 |
| [T08](T08-trace-only.md) | Make source references trace-only and state the context rule | 3 | P1 | Complete | T02 |
| [T09](T09-classify-rules.md) | Classify the orgModel's existing rules with the owner | 4 | P0 | Complete | T02 |
| [T10](T10-migrate-rules.md) | Migrate the orgModel's rules | 4 | P0 | Complete | T04, T05, T09 |
| [T11](T11-gate-and-catalogue.md) | Gate, catalogue and integration | 4 | P1 | Complete | T03, T04 |
| [T12](T12-tests.md) | Fixtures and tests across the skills | 5 | P0 | Complete | T06, T07, T08, T10, T11 |
| [T13](T13-owner-review.md) | Review the migrated rules with the owner | 5 | P1 | Complete | T10 |
| [T14](T14-docs-and-closeout.md) | Document rules and close the project | 5 | P0 | Complete | T12, T13 |

## Progress Against Schedule
Schedule set 2026-12-30 ([schedule](../artifacts/Analysis/project-schedule.md)), calendar uncommitted: 20.14 working days for one person on the PERT estimates, plus a 2.49-day buffer. At the recorded pace of PRJ-12 to PRJ-15, about 3–9 hours.

| Date | Task | Estimate (person-days) | Actual |
|---|---|---|---|
| 2026-12-30 | T01 | 1.62 | about 30 minutes, plus the owner's review |
| 2026-12-30 | T02 | 1.08 | about 10 minutes |
| 2026-12-30 | T03 | 1.67 | about 30 minutes, including the starter gate and catalogue row |
| 2026-12-30 | T04 | 1.62 | about 20 minutes |
| 2026-12-30 | T05 | 1.62 | about 30 minutes, including RL-8 citations and RL-10 links (check_rules.py does them all) |
| 2026-12-30 | T06 | 1.67 | about 25 minutes |
| 2026-12-30 | T07 | 0.54 | about 15 minutes |
| 2026-12-30 | T08 | 1.62 | about 15 minutes; the checks (RL-5, RL-10) came with T05 |
| 2026-12-30 | T09 | 2.17 | about 30 minutes; the owner accepted all ten recommendations |
| 2026-12-30 | T10 | 2.0 | about 40 minutes, mostly finding exact quotes |
| 2026-12-30 | T11 | 1.08 | about 15 minutes; the gate came with T03 |
| 2026-12-30 | T12 | 1.62 | about 25 minutes, including relative paths in rule findings |
| 2026-12-30 | T13 | 0.71 | about 15 minutes, including the BR-048 fix and the --render naming fix |
| 2026-12-31 | T14 | 1.12 | about 20 minutes, plus the owner's sign-off |

## Blockers
- None
