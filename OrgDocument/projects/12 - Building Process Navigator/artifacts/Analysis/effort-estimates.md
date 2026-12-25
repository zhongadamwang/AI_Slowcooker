# Effort Estimates — PRJ-12 Building Process Navigator

**Generated**: 2026-12-24  
**Methods**: PERT three-point, complexity points, analogy with PRJ-08's tasks, risk review  
**Unit**: conventional person-days; the calibrated duration applies this team's recorded pace

## Summary

| Measure | Value |
|---|---|
| Expected effort (PERT) | 34.88 person-days |
| Range (optimistic – pessimistic) | 20.75 – 64.5 person-days |
| 80 % interval (widened ×1.5) | 31.04 – 38.72 person-days |
| Critical path effort | 20.95 person-days (T12, T15, T16, T18, T19, T20, T24, T25, T26) |
| **Calibrated duration** | **4 – 7 calendar days** at the pace of PRJ-08 and Phase 0 |

PRJ-08 (the org model map) was estimated the same way at 43.4 person-days and was finished in 5 calendar days; Phase 0 of this project took 2. Both are recorded in their task files. The PERT figures stay the conventional basis the planning skills use; the calibrated duration is the better forecast for this team.

## Task Estimates

| Task | Title | O / M / P | Expected | Confidence | Calibrated | Analogy |
|---|---|---|---|---|---|---|
| T12 | Create the edps-process-navigator skill | 0.25 / 0.5 / 1 | 0.54 | 96 % | 0.06–0.11 d | — |
| T13 | Build scene data from every process | 2.5 / 3.5 / 7 | 3.92 | 64 % | 0.45–0.78 d | PRJ-08 T06 + T07 |
| T14 | Derive participant roles and the items passed | 1 / 1.5 / 3 | 1.67 | 84 % | 0.19–0.33 d | — |
| T15 | Design the scene with the owner | 1.5 / 2.5 / 5 | 2.75 | 52 % | 0.32–0.55 d | PRJ-08 T08 |
| T16 | Figure sets: core, contract, default and this organization's set | 1.5 / 2.5 / 6 | 2.92 | 52 % | 0.34–0.58 d | — |
| T17 | Assemble the single-page navigator | 1 / 1.5 / 3 | 1.67 | 84 % | 0.19–0.33 d | PRJ-08 T09 |
| T18 | Render a scene on the stage | 2 / 3 / 6 | 3.33 | 64 % | 0.38–0.67 d | PRJ-08 T10 |
| T19 | Step through a scene | 2 / 3 / 6 | 3.33 | 64 % | 0.38–0.67 d | PRJ-08 T11 |
| T20 | Animate a scene | 1.5 / 2 / 4.5 | 2.33 | 76 % | 0.27–0.47 d | — |
| T21 | Move between levels and processes | 1.5 / 2.5 / 5 | 2.75 | 84 % | 0.32–0.55 d | PRJ-08 T11 |
| T22 | Open a model's flow, domain model and sub-processes | 1.5 / 2 / 4 | 2.25 | 76 % | 0.26–0.45 d | — |
| T23 | Link the navigator and the org model map both ways | 1 / 1.5 / 3 | 1.67 | 76 % | 0.19–0.33 d | PRJ-08 T14 |
| T24 | Test the navigator and complete its gate | 1.5 / 2 / 4 | 2.25 | 84 % | 0.26–0.45 d | PRJ-08 T15 |
| T25 | Walk through the navigator with the owner | 1 / 1.5 / 4 | 1.83 | 52 % | 0.21–0.37 d | PRJ-08 T13 |
| T26 | Document the navigator and close the project | 1 / 1.5 / 3 | 1.67 | 96 % | 0.19–0.33 d | PRJ-08 T14 + T16 |

## Rationale

- **T12**: Skeleton files and catalogue rows in the pattern of the existing skills; the suite's structure check says when it is done.
- **T13**: The participant parser exists; the new work is a message reader that keeps labels, arrow kinds and alt/opt/loop blocks, the level links, and a versioned format with a validator.
- **T14**: Rules are settled (OQ-1, OQ-7); the work is applying them to 114 entity messages and the reply bundles, with tests.
- **T15**: Design decided with the owner, including the alt/opt/loop question; the mock is built from real data. Owner review time is the main uncertainty.
- **T16**: No earlier project drew figures; a small flat set keeps it bounded, but quality and the owner's taste make the upper end wide.
- **T17**: Follows the map's page builder; inlines data, script, styles and SVG into one file.
- **T18**: Layout rules for 4 to 15 participants and boxes; overlap-free placement is the hard part.
- **T19**: Step state with exact back, item movement, captions and block handling across 268 messages.
- **T20**: Builds on the step engine; timing, paths and reduced motion.
- **T21**: Process picker, stepping in and back to the same step, breadcrumb; the level links come from T13.
- **T22**: Structured parts of process.md and domain-model.md at build time; keeping the page light decides the effort.
- **T23**: An additive deep link in the map plus links back; the map's suite must keep passing.
- **T24**: Fixture and repository tests, headless page tests that skip without a browser, and the gate.
- **T25**: Walkthrough plus agreed refinements; how much the owner asks to change sets the upper end.
- **T26**: Skill docs, the rebuild step in the skills that update the orgModel, and close-out.

## By Category

| Category | Tasks | Effort (person-days) |
|---|---|---|
| integration | 2 | 2.21 |
| development | 8 | 21.25 |
| design | 2 | 5.67 |
| testing | 2 | 4.08 |
| documentation | 1 | 1.67 |

Confidence and assumptions: [estimation-confidence.md](estimation-confidence.md). Schedule: [project-schedule.md](project-schedule.md).
