# Estimation Confidence — PRJ-16

**Generated**: 2026-12-30

## Data Behind the Estimates

- **PERT and complexity points** for every task, with the complexity dimensions scored 1–5.
- **Analogies** with PRJ-14 and PRJ-15 tasks where the work is alike; T04, T07, T08 and T09 have none.
- **Recorded pace**: PRJ-12 to PRJ-15, 94.14 person-days together, took about 35 hours, recorded per task; the last two ran faster (0.25, 0.16) than the first two (0.43, 0.49).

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
| T08 | 4 | 3 | 52 % |
| T09 | 4 | 4 | 36 % |
| T10 | 3 | 3 | 64 % |
| T11 | 1 | 1 | 96 % |
| T12 | 2 | 2 | 84 % |
| T13 | 4 | 3 | 52 % |
| T14 | 1 | 1 | 96 % |

## Where the Estimates Could Be Wrong

- **T01**: the owner may want more than one design round; the worked rules for one real model keep rounds short.
- **T04**: the Business Rules heading marks a section boundary for place_classes.py and the lifecycle format; moving it touches tested code.
- **T08**: what can be checked as trace-only is the least defined part; the check may shrink to what text alone decides, the rest left to T13.
- **T09**: 63 statements need classifying and tracing; sources may be unknown for many, and the owner decides the doubtful ones.
- **T10**: the migration changes 14 orgModel models and their navigation pages; alignment and hierarchy checks must stay clean.

## Calibration

Measured pace: 0.43 (PRJ-12), 0.49 (PRJ-13), 0.25 (PRJ-14) and 0.16 (PRJ-15) hours per estimated person-day. Range used: 0.15–0.45. Actual hours are recorded per task in [task tracking](../../tasks/task-tracking.md#progress-against-schedule) to refine it.
