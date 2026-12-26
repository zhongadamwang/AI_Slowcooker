# Estimation Confidence — PRJ-13

**Generated**: 2026-12-25

## Data Behind the Estimates

- **PERT and complexity points** for every task, with the complexity dimensions scored 1–5.
- **Analogies** with PRJ-12 tasks where the work is alike; T04, T05, T08, T10, T11 and T13 have none.
- **Recorded pace**: PRJ-12's T12–T26, estimated at 34.88 person-days, took about 15 hours, recorded per task in hours. This is the first calibration from hours rather than calendar days, so it is a measurement, though from one project.

## How Confidence Is Scored

Confidence = 100 − (U × R) / 25, with U = uncertainty (1–5) × 10 and R = risk (1–5) × 10. 84 % or more: well defined; 63–76 %: some unknowns; below 63 %: needs a decision first.

| Task | Uncertainty | Risk | Confidence |
|---|---|---|---|
| T01 | 4 | 3 | 52 % |
| T02 | 3 | 3 | 64 % |
| T03 | 2 | 2 | 84 % |
| T04 | 3 | 3 | 64 % |
| T05 | 3 | 3 | 64 % |
| T06 | 3 | 3 | 64 % |
| T07 | 2 | 3 | 76 % |
| T08 | 3 | 2 | 76 % |
| T09 | 1 | 1 | 96 % |
| T10 | 2 | 2 | 84 % |
| T11 | 2 | 2 | 84 % |
| T12 | 2 | 2 | 84 % |
| T13 | 2 | 2 | 84 % |
| T14 | 4 | 3 | 52 % |
| T15 | 1 | 1 | 96 % |

## Where the Estimates Could Be Wrong

- **T01**: the owner may want more than one design round; the mock keeps rounds short.
- **T05**: a missed input leaves pages stale; the tests change each input in turn.
- **T06**: the map's hierarchy-wide features (level tabs, tree) are replaced, which may touch more of map-page.js than expected.
- **T14**: feedback may add fixes; larger changes become new tasks.

## Calibration

Measured pace: 0.43 hours per estimated person-day (PRJ-12). Range used: 0.3–0.6. Actual hours are recorded per task in [task tracking](../../tasks/task-tracking.md#progress-against-schedule) to refine it.
