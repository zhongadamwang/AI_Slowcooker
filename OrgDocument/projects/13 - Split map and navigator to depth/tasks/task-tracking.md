# Task Tracking - Split map and navigator to depth

**Project**: 13 - Split map and navigator to depth
**Last Updated**: 2026-12-25
**Total Tasks**: 15
**Completed**: 15
**In Progress**: 0
**Not Started**: 0
**Blocked**: 0

## Task List

| Task | Title | Phase | Priority | Status | Depends On |
|---|---|---|---|---|---|
| [T01](T01-per-level-design.md) | Design the per-level pages and the Model navigation folder | 1 | P0 | Complete | — |
| [T02](T02-per-level-map-data.md) | Build map data for one level | 2 | P0 | Complete | T01 |
| [T03](T03-per-level-scene-data.md) | Build scene data for one level | 2 | P0 | Complete | T01 |
| [T04](T04-shared-files.md) | Write the shared files once | 2 | P0 | Complete | T01 |
| [T05](T05-incremental-build.md) | Build only the pages whose inputs changed | 2 | P0 | Complete | T02, T03, T04 |
| [T06](T06-per-level-map-page.md) | Map page for one level | 3 | P0 | Complete | T02, T04 |
| [T07](T07-per-level-navigator-page.md) | Navigator page for one level | 3 | P0 | Complete | T03, T04 |
| [T08](T08-organization-level-pages.md) | Organization-level pages at the root | 3 | P1 | Complete | T06, T07 |
| [T09](T09-orgmodel-update-build.md) | edps-orgmodel-update runs the incremental build | 4 | P1 | Complete | T05 |
| [T10](T10-model-folder-links.md) | Link each model folder to its pages | 4 | P1 | Complete | T01 |
| [T11](T11-move-the-pages.md) | Build this organization's pages and retire the root pages | 4 | P1 | Complete | T05, T06, T07, T08 |
| [T12](T12-tests-and-gates.md) | Tests and gates for the per-level pages | 5 | P0 | Complete | T05, T06, T07, T08 |
| [T13](T13-measure-the-cost.md) | Measure the rebuild cost against a full rebuild | 5 | P1 | Complete | T05 |
| [T14](T14-owner-walkthrough.md) | Walk through the per-level pages with the owner | 5 | P1 | Complete | T11, T12 |
| [T15](T15-docs-and-closeout.md) | Document the per-level pages and close the project | 5 | P0 | Complete | T09, T10, T13, T14 |

## Progress Against Schedule
Schedule set 2026-12-25 ([schedule](../artifacts/Analysis/project-schedule.md)), calendar uncommitted: 27.71 working days for one person on the PERT estimates, plus a 3.37-day buffer. At PRJ-12's recorded pace, about 8–17 hours.

| Date | Task | Estimate (person-days) | Actual |
|---|---|---|---|
| 2026-12-25 | T01 | 2.17 | about 2.5 hours, including rebuilding the mock from today's pages after the owner's first review |
| 2026-12-25 | T02 | 2.75 | about 1 hour |
| 2026-12-25 | T03 | 2.17 | about 30 minutes |
| 2026-12-25 | T04 | 1.17 | about 45 minutes, including creating the edps-model-navigation skill |
| 2026-12-25 | T05 | 2.75 | about 1 hour |
| 2026-12-25 | T06 | 3.33 | about 1.25 hours |
| 2026-12-25 | T07 | 2.75 | about 1 hour |
| 2026-12-25 | T08 | 1.67 | about 30 minutes |
| 2026-12-25 | T09 | 0.54 | about 10 minutes |
| 2026-12-25 | T10 | 1.08 | about 30 minutes |
| 2026-12-25 | T11 | 1.08 | about 30 minutes |
| 2026-12-25 | T12 | 2.25 | about 20 minutes (most tests were written with each task) |
| 2026-12-25 | T13 | 1.08 | about 1 hour, including three fixes the measurement found |
| 2026-12-25 | T14 | 1.25 | about 2 hours over two rounds, including the map changes from round 1 (R-034 to R-036) |
| 2026-12-25 | T15 | 1.67 | about 30 minutes |

## Blockers
- None
