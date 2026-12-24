# Estimation Confidence — PRJ-12

**Generated**: 2026-12-24

## Data Behind the Estimates

- **PERT and complexity points** for every task, with the complexity dimensions scored 1–5.
- **Analogies** with PRJ-08 tasks where the work is alike (similarity 0.5–0.8); T12, T14, T16, T20 and T22 have none.
- **Recorded pace**: PRJ-08's 16 tasks, estimated at 43.38 person-days, were done in 5 calendar days (2026-12-10 to 2026-12-14); Phase 0 of this project, 11 tasks, in 2 (2026-12-23 to 2026-12-24). Actual effort was recorded per task only as 'under 1 day', not in hours, so the pace factor is a range (0.115–0.2 calendar days per estimated person-day), not a measurement.

## How Confidence Is Scored

Confidence = 100 − (U × R) / 25, with U = uncertainty (1–5) × 10 and R = risk (1–5) × 10. 84 % or more: well defined; 63–76 %: some unknowns; below 63 %: needs a decision first.

| Task | Uncertainty | Risk | Confidence |
|---|---|---|---|
| T12 | 1 | 1 | 96 % |
| T13 | 3 | 3 | 64 % |
| T14 | 2 | 2 | 84 % |
| T15 | 4 | 3 | 52 % |
| T16 | 4 | 3 | 52 % |
| T17 | 2 | 2 | 84 % |
| T18 | 3 | 3 | 64 % |
| T19 | 3 | 3 | 64 % |
| T20 | 3 | 2 | 76 % |
| T21 | 2 | 2 | 84 % |
| T22 | 3 | 2 | 76 % |
| T23 | 2 | 3 | 76 % |
| T24 | 2 | 2 | 84 % |
| T25 | 4 | 3 | 52 % |
| T26 | 1 | 1 | 96 % |

## Assumptions

- One developer working with an AI assistant, as on PRJ-08 and Phase 0.
- The owner is available for the design review (T15), the art acceptance (T16) and the walkthrough (T25) within a day of being asked.
- The collaboration diagrams keep their Read/Write convention; no model change is needed (R-018).
- The interval is widened ×1.5 because the earlier actuals are not in hours.

## Lowest-Confidence Tasks

- **T15, T16, T25** depend on the owner's judgement (design, art, feel). Their pessimistic ends assume a second round.
- **T13, T18, T19** carry most technical risk: the message reader, overlap-free layout, and exact back-stepping.

## Recalibration

Record each task's actual effort in hours in its task file when it finishes, so the next estimate can use a measured pace.
