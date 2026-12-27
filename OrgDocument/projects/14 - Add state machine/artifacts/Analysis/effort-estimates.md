# Effort Estimates — PRJ-14 Add state machine

**Generated**: 2026-12-25  
**Methods**: PERT three-point, complexity points, analogy with PRJ-12's and PRJ-13's tasks, risk review  
**Unit**: conventional person-days; the calibrated hours apply this team's recorded pace

## Summary

| Measure | Value |
|---|---|
| Expected effort (PERT) | 16.07 person-days |
| Range (optimistic – pessimistic) | 8.0 – 30.5 person-days |
| 80 % interval | 14.62 – 17.52 person-days |
| Critical path effort | 11.5 person-days (T01, T02, T03, T05, T09, T10, T12) |
| **Calibrated effort** | **about 5–10 hours**, likely within one calendar day plus the owner's reviews |

PRJ-12 (34.88 person-days, about 15 hours) and PRJ-13 (27.71 person-days, about 13.5 hours) were estimated the same way and recorded per task: 0.43 and 0.49 hours per estimated person-day, with single tasks between about 0.1 and 1.6. The calibrated range uses 0.3–0.6. The PERT figures stay the conventional basis the planning skills use; the calibrated hours are the better forecast for this team.

## Task Estimates

| Task | Title | O / M / P | Expected | Confidence | Calibrated | Analogy |
|---|---|---|---|---|---|---|
| T01 | Design the lifecycle notation and the checks | 0.75 / 1.5 / 3 | 1.62 | 64 % | 0.5–1.0 h | PRJ-13 T01 (2.17 pd; about 2.5 h) |
| T02 | Read and check lifecycles | 1 / 2 / 4 | 2.17 | 64 % | 0.7–1.3 h | PRJ-13 T02 (2.75 pd; about 1 h) |
| T03 | Compare lifecycles with the messages | 1 / 1.5 / 3 | 1.67 | 64 % | 0.5–1.0 h | PRJ-13 T03 (2.17 pd; about 30 min) |
| T04 | Find the entities that need a lifecycle | 0.5 / 1 / 2 | 1.08 | 76 % | 0.3–0.6 h | — |
| T05 | Propose draft lifecycles | 1 / 1.5 / 3 | 1.67 | 64 % | 0.5–1.0 h | — |
| T06 | Existing skills keep lifecycles and run the check | 0.5 / 1 / 2 | 1.08 | 84 % | 0.3–0.6 h | PRJ-13 T09 (0.54 pd; about 10 min) |
| T07 | Gate, catalogue and suite for the new skill | 0.5 / 1 / 2 | 1.08 | 96 % | 0.3–0.6 h | PRJ-13 T04 part (S44 catalogue, gate) |
| T08 | Confirm which of this organization's entities need a lifecycle | 0.25 / 0.5 / 1.5 | 0.62 | 52 % | 0.2–0.4 h | — |
| T09 | Write and check this organization's lifecycles | 1 / 2 / 4 | 2.17 | 52 % | 0.7–1.3 h | PRJ-10 (orgModel revisions) |
| T10 | Tests across the skills | 0.5 / 1 / 2 | 1.08 | 84 % | 0.3–0.6 h | PRJ-13 T12 (2.25 pd; about 20 min) |
| T11 | Review the lifecycles with the owner | 0.25 / 0.5 / 2 | 0.71 | 52 % | 0.2–0.4 h | PRJ-13 T14 (1.25 pd; about 2 h over two rounds) |
| T12 | Document the lifecycles and close the project | 0.75 / 1 / 2 | 1.12 | 96 % | 0.3–0.7 h | PRJ-13 T15 (1.67 pd; about 30 min) |

## Rationale

- **T01**: Design note with two worked lifecycles; settles syntax, message matching, recorded decisions and check codes. The owner's review is the main uncertainty.
- **T02**: New skill folder, a reader for a subset of stateDiagram-v2 and the structural checks; Mermaid's syntax breadth is the risk.
- **T03**: Reads every collaboration diagram's messages and class homes through the hierarchy metadata, and the navigator's verbs; matching rules from T01.
- **T04**: A rule over class properties and messages, plus a place to record the owner's decisions.
- **T05**: Drafts from status values and message order; writing one section without touching the rest of the file needs care.
- **T06**: Two skills' instructions and templates keep the section and run the check; finding any other writer of domain-model.md.
- **T07**: Gate file, catalogue row, INDEX and README rows, suite entry.
- **T08**: Mostly the owner's time over a list of up to 54 entities.
- **T09**: Propose, refine and apply lifecycles for the confirmed entities and clear the warnings; inconsistent messages may surface.
- **T10**: Most tests are written with each task; this closes the gaps and checks independence from the orgModel.
- **T11**: The owner's time; feedback may add fixes.
- **T12**: SKILL.md files, catalogue, change summary, sign-off.
