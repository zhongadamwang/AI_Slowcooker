# Effort Estimates — PRJ-15 Add API model

**Generated**: 2026-12-26  
**Methods**: PERT three-point, complexity points, analogy with PRJ-13's and PRJ-14's tasks, risk review  
**Unit**: conventional person-days; the calibrated hours apply this team's recorded pace

## Summary

| Measure | Value |
|---|---|
| Expected effort (PERT) | 15.48 person-days |
| Range (optimistic – pessimistic) | 8.0 – 29 person-days |
| 80 % interval | 14.17 – 16.79 person-days |
| Critical path effort | 9.32 person-days (T01, T02, T03, T07, T08, T10, T12) |
| **Calibrated effort** | **about 4–8 hours**, likely within one or two sessions plus the owner's reviews |

PRJ-12 (34.88 person-days, about 15 hours), PRJ-13 (27.71, about 13.5 hours) and PRJ-14 (16.07, about 4 hours) were estimated the same way and recorded per task: 0.43, 0.49 and 0.25 hours per estimated person-day. The calibrated range uses 0.25–0.5. The PERT figures stay the conventional basis the planning skills use; the calibrated hours are the better forecast for this team.

## Task Estimates

| Task | Title | O / M / P | Expected | Confidence | Calibrated | Analogy |
|---|---|---|---|---|---|---|
| T01 | Design the API model and its checks | 0.75 / 1.5 / 3 | 1.62 | 64 % | 0.4–0.8 h | PRJ-14 T01 (1.62 pd; about 30 min) |
| T02 | Add the API model to the alignment contract | 0.5 / 1 / 2 | 1.08 | 84 % | 0.3–0.5 h | — |
| T03 | Create the edps-api-generatemodel skill | 1 / 1.5 / 3 | 1.67 | 64 % | 0.4–0.8 h | PRJ-14 T02 (2.17 pd; about 30 min) |
| T04 | Check API model references in the alignment round | 0.75 / 1.5 / 3 | 1.62 | 64 % | 0.4–0.8 h | — |
| T05 | Match operations to collaboration messages | 1 / 1.5 / 3 | 1.67 | 64 % | 0.4–0.8 h | PRJ-14 T03 (1.67 pd; about 25 min) |
| T06 | Report a missing API model | 0.5 / 1 / 2 | 1.08 | 64 % | 0.3–0.5 h | PRJ-14 T04 (1.08 pd) |
| T07 | Add an API-only boundary to the worked example | 1 / 1.5 / 3 | 1.67 | 84 % | 0.4–0.8 h | — |
| T08 | Alignment fixtures for the API model | 0.5 / 1 / 2 | 1.08 | 84 % | 0.3–0.5 h | — |
| T09 | Gate, catalogue and integration | 0.5 / 1 / 2 | 1.08 | 96 % | 0.3–0.5 h | PRJ-14 T07 (1.08 pd; about 10 min) |
| T10 | Tests across the skills | 0.5 / 1 / 2 | 1.08 | 84 % | 0.3–0.5 h | PRJ-14 T10 (1.67 pd; about 10 min) |
| T11 | Review the worked API model with the owner | 0.25 / 0.5 / 2 | 0.71 | 52 % | 0.2–0.4 h | PRJ-14 T11 (0.71 pd) |
| T12 | Document the API model and close the project | 0.75 / 1 / 2 | 1.12 | 96 % | 0.3–0.6 h | PRJ-14 T12 (1.08 pd; about 25 min) |

## Rationale

- **T01**: Design note with a worked API model; settles the JSON shape, data in domain terms, which actors count, message matching and finding codes. The owner's review is the main uncertainty.
- **T02**: Additive sections in the alignment contract: shape, layout, report fields, compatibility notes.
- **T03**: New skill folder: SKILL.md modelled on edps-ui-generatemodel, and a script that checks api-model.json and writes api-model.md.
- **T04**: Extend the alignment loader and validator, which are about 600 lines with their own report format; keep existing fixtures passing.
- **T05**: The validator reads collaboration.md for the first time: entry participant, outside actors' messages, matching both ways.
- **T06**: A rule over use-case actors and a missing-model finding; existing fixtures with external-system actors may need review.
- **T07**: A new boundary in the three-level worked example: main.md, domain model, collaboration diagram, use-case model and scripts, empty UI model, API model.
- **T08**: Four fixtures derived from the valid one, each with an expected report; run_fixtures.py.
- **T09**: Gate file, catalogue row and round order, INDEX and README rows, hand-on mentions in three neighbouring skills.
- **T10**: Most tests are written with each task; this closes the gaps and checks independence from the orgModel.
- **T11**: The owner's time; feedback may add fixes.
- **T12**: SKILL.md files, catalogue, change summary, sign-off.
