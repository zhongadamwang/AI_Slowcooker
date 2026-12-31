# Effort Estimates — PRJ-16 Extract rules

**Generated**: 2026-12-30  
**Methods**: PERT three-point, complexity points, analogy with PRJ-14's and PRJ-15's tasks, risk review  
**Unit**: conventional person-days; the calibrated hours apply this team's recorded pace

## Summary

| Measure | Value |
|---|---|
| Expected effort (PERT) | 20.14 person-days |
| Range (optimistic – pessimistic) | 10.0 – 37 person-days |
| 80 % interval | 18.54 – 21.74 person-days |
| Critical path effort | 10.73 person-days (T01, T02, T03, T04, T10, T12, T14) |
| **Calibrated effort** | **about 3–9 hours**, likely two or three sessions plus the owner's reviews, mostly the classification in T09 |

PRJ-12 (34.88 person-days, about 15 hours), PRJ-13 (27.71, about 13.5 hours), PRJ-14 (16.07, about 4 hours) and PRJ-15 (15.48, about 2.5 hours) were estimated the same way and recorded per task: 0.43, 0.49, 0.25 and 0.16 hours per estimated person-day. The calibrated range uses 0.15–0.45, wider at the top than PRJ-15's pace because this project changes the real orgModel and needs the owner's judgement on 63 statements. The PERT figures stay the conventional basis the planning skills use; the calibrated hours are the better forecast for this team.

## Task Estimates

| Task | Title | O / M / P | Expected | Confidence | Calibrated | Analogy |
|---|---|---|---|---|---|---|
| T01 | Design the rules format and its checks | 0.75 / 1.5 / 3 | 1.62 | 64 % | 0.2–0.7 h | PRJ-15 T01 (1.62 pd; about 20 min) |
| T02 | Add rules to the alignment contract | 0.5 / 1 / 2 | 1.08 | 84 % | 0.2–0.5 h | PRJ-15 T02 (1.08 pd; about 10 min) |
| T03 | Create the rules extraction skill | 1 / 1.5 / 3 | 1.67 | 64 % | 0.3–0.8 h | PRJ-15 T03 (1.67 pd; about 25 min) |
| T04 | Apply accepted rules with edps-orgmodel-update | 0.75 / 1.5 / 3 | 1.62 | 64 % | 0.2–0.7 h | — |
| T05 | Check rules in the alignment round | 0.75 / 1.5 / 3 | 1.62 | 64 % | 0.2–0.7 h | PRJ-15 T04 (1.62 pd; about 30 min with T05-T06) |
| T06 | Cite rules from use-case scripts and API errors | 1 / 1.5 / 3 | 1.67 | 64 % | 0.3–0.8 h | PRJ-15 T05 (1.67 pd) |
| T07 | Let lifecycle transitions cite rules | 0.25 / 0.5 / 1 | 0.54 | 84 % | 0.1–0.2 h | — |
| T08 | Make source references trace-only and state the context rule | 0.75 / 1.5 / 3 | 1.62 | 52 % | 0.2–0.7 h | — |
| T09 | Classify the orgModel's existing rules with the owner | 1 / 2 / 4 | 2.17 | 36 % | 0.3–1.0 h | — |
| T10 | Migrate the orgModel's rules | 1 / 2 / 3 | 2.0 | 64 % | 0.3–0.9 h | PRJ-14 orgModel lifecycles (six models) |
| T11 | Gate, catalogue and integration | 0.5 / 1 / 2 | 1.08 | 96 % | 0.2–0.5 h | PRJ-15 T09 (1.08 pd; about 10 min) |
| T12 | Fixtures and tests across the skills | 0.75 / 1.5 / 3 | 1.62 | 84 % | 0.2–0.7 h | PRJ-15 T08 and T10 (2.16 pd; about 25 min) |
| T13 | Review the migrated rules with the owner | 0.25 / 0.5 / 2 | 0.71 | 52 % | 0.1–0.3 h | PRJ-15 T11 (0.71 pd) |
| T14 | Document rules and close the project | 0.75 / 1 / 2 | 1.12 | 96 % | 0.2–0.5 h | PRJ-15 T12 (1.12 pd; about 15 min) |

## Rationale

- **T01**: Design note covering the rules format, ID scheme, kinds and targets, source reference, citation syntax, findings and the context rule, with one real model's rules rewritten. The owner's review is the main uncertainty.
- **T02**: Additive contract sections: shape, home, source reference, citations, report fields.
- **T03**: New skill folder: SKILL.md for extraction from five kinds of analysis output, and a script that checks rules.json and writes rules.md.
- **T04**: edps-orgmodel-update gains a targeted write like class placement; place_classes.py and the lifecycle format find sections by the Business Rules heading and must keep working.
- **T05**: Load rules.json in the alignment loader; check home, targets, sources and unused rules without changing the report shape.
- **T06**: Citation syntax in two other skills, a citation check, and rules added to the API worked example, which must still render exactly.
- **T07**: A citation column or marker in the Lifecycles section and one more finding in check_lifecycles.py.
- **T08**: Deciding what text can be checked as trace-only is the least defined part of the project; the context rule goes in three places.
- **T09**: 63 statements in 14 models to classify, home and trace through earlier projects and git history; the owner's judgement on the doubtful ones.
- **T10**: rules.md and rules.json in up to 14 models through edps-orgmodel-update, pointers, navigation rebuild, alignment and hierarchy checks.
- **T11**: Gate file, catalogue row and order, INDEX and README rows, hand-on lines in five analysis skills.
- **T12**: Four or more fixtures with expected reports, closing test gaps, the run without the orgModel.
- **T13**: The owner's time, including questions to an agent with only the orgModel in context; feedback may add fixes.
- **T14**: SKILL.md files, catalogue, change summary, sign-off.
