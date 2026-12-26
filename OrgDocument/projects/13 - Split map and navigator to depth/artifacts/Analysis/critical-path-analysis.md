# Critical Path Analysis — PRJ-13

**Generated**: 2026-12-25

## Critical Path

T01 → T02 → T06 → T08 → T12 → T14 → T15: 15.09 days (SD 1.27), on the unconstrained network.

| Task | Title | Duration | Early start | Late start |
|---|---|---|---|---|
| T01 | Design the per-level pages and the Model navigation folder | 2.17 | 0 | 0.0 |
| T02 | Build map data for one level | 2.75 | 2.17 | 2.17 |
| T06 | Map page for one level | 3.33 | 4.92 | 4.92 |
| T08 | Organization-level pages at the root | 1.67 | 8.25 | 8.25 |
| T12 | Tests and gates for the per-level pages | 2.25 | 9.92 | 9.92 |
| T14 | Walk through the per-level pages with the owner | 1.25 | 12.17 | 12.17 |
| T15 | Document the per-level pages and close the project | 1.67 | 13.42 | 13.42 |

## Near-Critical Tasks

| Task | Slack |
|---|---|
| T03 | 1.16 |
| T07 | 1.16 |
| T11 | 1.17 |

## Compression Options

- Start T10 (model-folder links) right after T01; it depends on nothing else.
- Run T03 and T04 beside T02, and T07 beside T06; with one person, interleave them where one waits on a review.
- T13 (measurement) can start as soon as T05 works, before the pages are finished.
