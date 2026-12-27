# Estimation Confidence — PRJ-15

**Generated**: 2026-12-26

## Data Behind the Estimates

- **PERT and complexity points** for every task, with the complexity dimensions scored 1–5.
- **Analogies** with PRJ-14 tasks where the work is alike; T02, T04, T07 and T08 have none.
- **Recorded pace**: PRJ-12, PRJ-13 and PRJ-14, 78.66 person-days together, took about 32.5 hours, recorded per task; PRJ-14 ran faster (0.25) than the other two (0.43, 0.49).

## How Confidence Is Scored

Confidence = 100 − (U × R) / 25, with U = uncertainty (1–5) × 10 and R = risk (1–5) × 10. 84 % or more: well defined; 63–76 %: some unknowns; below 63 %: needs a decision first.

| Task | Uncertainty | Risk | Confidence |
|---|---|---|---|
| T01 | 3 | 3 | 64 % |
| T02 | 2 | 2 | 84 % |
| T03 | 3 | 3 | 64 % |
| T04 | 3 | 3 | 64 % |
| T05 | 3 | 3 | 64 % |
| T06 | 3 | 3 | 64 % |
| T07 | 2 | 2 | 84 % |
| T08 | 2 | 2 | 84 % |
| T09 | 1 | 1 | 96 % |
| T10 | 2 | 2 | 84 % |
| T11 | 4 | 3 | 52 % |
| T12 | 1 | 1 | 96 % |

## Where the Estimates Could Be Wrong

- **T01**: the owner may want more than one design round; the worked API model keeps rounds short.
- **T04, T05**: the alignment validator has its own report format and five fixtures; changes must keep every existing fixture's expected report.
- **T06**: existing fixtures with external-system actors may start reporting a missing API model; each needs the owner's decision.
- **T11**: feedback may add fixes; larger changes become new tasks.

## Calibration

Measured pace: 0.43 (PRJ-12), 0.49 (PRJ-13) and 0.25 (PRJ-14) hours per estimated person-day. Range used: 0.25–0.5. Actual hours are recorded per task in [task tracking](../../tasks/task-tracking.md#progress-against-schedule) to refine it.
