# Task Breakdown Structure

## Project Overview
- **Project**: PRJ-12 Building Process Navigator
- **Generated**: 2026-12-24
- **Tasks**: 15 (T12-T26), in 4 phases
- **Before these**: Phase 0 (T01-T11, entity placement fixes), complete and signed off 2026-12-24
- **Sources**: [requirements](requirements.md) R-001 to R-022, [goals](goals.md) SC-001 to SC-006
- **Estimates**: not yet; `edps-plan-estimateeffort` fills them

## Phase Breakdown

### Phase 1 - Scene Data

Read every process into scenes: participants, messages, levels, roles and the items passed.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T12](../../tasks/T12-navigator-skill-scaffold.md) | Create the edps-process-navigator skill | integration | P0 | — | R-016, R-011 |
| [T13](../../tasks/T13-scene-data-builder.md) | Build scene data from every process | development | P0 | T12 | R-001, R-011, R-012, R-019 |
| [T14](../../tasks/T14-roles-and-items.md) | Derive participant roles and the items passed | development | P0 | T13 | R-006, R-007, R-015, R-018, R-022 |

### Phase 2 - Look and Feel

Settle the scene design with the owner and draw the figure and icon set.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T15](../../tasks/T15-scene-design.md) | Design the scene with the owner | design | P0 | T12 | R-002, R-003, R-008, R-016 |
| [T16](../../tasks/T16-figure-and-icon-set.md) | Figure sets: core, contract, default and this organization's set | design | P0 | T15 | R-004, R-005, R-006, R-007, R-015, R-021 |

### Phase 3 - The Page

Build the single-page navigator: stage, step-through, animation, levels, model access and map links. Starts after Phase 1 - Scene Data, Phase 2 - Look and Feel.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T17](../../tasks/T17-page-builder.md) | Assemble the single-page navigator | development | P0 | T12, T13 | R-016 |
| [T18](../../tasks/T18-stage-rendering.md) | Render a scene on the stage | development | P0 | T14, T16, T17 | R-001, R-004, R-005, R-015 |
| [T19](../../tasks/T19-step-through-playback.md) | Step through a scene | development | P0 | T18 | R-006, R-007, R-010, R-019, R-020 |
| [T20](../../tasks/T20-animation.md) | Animate a scene | development | P1 | T19 | R-008, R-009 |
| [T21](../../tasks/T21-level-navigation.md) | Move between levels and processes | development | P0 | T18 | R-011, R-012, R-019 |
| [T22](../../tasks/T22-model-access.md) | Open a model's flow, domain model and sub-processes | development | P1 | T21 | R-013 |
| [T23](../../tasks/T23-map-links.md) | Link the navigator and the org model map both ways | integration | P1 | T21 | R-014, R-017 |

### Phase 4 - Verify and Release

Test, walk through with the owner, document and sign off. Starts after Phase 3 - The Page.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T24](../../tasks/T24-tests-and-gate.md) | Test the navigator and complete its gate | testing | P0 | T19, T20, T21, T22, T23 | R-016, R-018, R-019, R-020 |
| [T25](../../tasks/T25-owner-walkthrough.md) | Walk through the navigator with the owner | testing | P1 | T24 | R-002, R-003, R-008 |
| [T26](../../tasks/T26-docs-and-closeout.md) | Document the navigator and close the project | documentation | P0 | T25 | R-011, R-014, R-016 |

## Dependency Analysis

**Provisional critical path**: T12 → T13 → T14 → T18 → T19 → T20 → T24 → T25 → T26

Parallel tracks: scene data (T13, T14) runs beside the design and art (T15, T16); after the stage (T18), step-through (T19) and level navigation (T21) run in parallel; model access (T22) and the map links (T23) both follow T21. `edps-plan-buildschedule` computes the real critical path once estimates exist.

### Requirement Coverage

| Requirement | Tasks |
|---|---|
| R-001 | T13, T18 |
| R-002 | T15, T25 |
| R-003 | T15, T25 |
| R-004 | T16, T18 |
| R-005 | T16, T18 |
| R-006 | T14, T16, T19 |
| R-007 | T14, T16, T19 |
| R-008 | T15, T20, T25 |
| R-009 | T20 |
| R-010 | T19 |
| R-011 | T12, T13, T21, T26 |
| R-012 | T13, T21 |
| R-013 | T22 |
| R-014 | T23, T26 |
| R-015 | T14, T16, T18 |
| R-016 | T12, T15, T17, T24, T26 |
| R-017 | T23 |
| R-018 | T14, T24 |
| R-019 | T13, T19, T21, T24 |
| R-020 | T19, T24 |
| R-021 | T16 |
| R-022 | T14 |

## Risk Assessment

| Task | Risk | Mitigation |
|---|---|---|
| T12 | Skill ID or catalogue order clashes with existing entries | Take the next free ID and run the catalogue check |
| T13 | Mermaid features the models may adopt later (par, critical, notes) are not read | Warn on unknown lines; the format version records what is supported |
| T14 | A future diagram writes an entity through another verb | Reported as a warning; the verb list lives in one place |
| T15 | Game style hurts legibility for a presenting audience | Check the mock on a projector-sized window and in dark mode |
| T16 | Drawing quality limits the real-life feel | Keep the set small and consistent; refine after the walkthrough (T25) |
| T17 | Page size grows with the orgModel | Measure the built size; data is shared across scenes |
| T18 | Wide scenes (15 participants) crowd the stage | Design rule for two rows; tested on the widest scene |
| T19 | Replies carrying several items are hard to read | Group them in one bundle icon with a count, as the design decides |
| T20 | Animation timing makes long scenes slow | Speed control; skip to next step |
| T21 | Deep trees lose the user | Breadcrumb and level indicator always visible |
| T22 | Rendering Markdown in a self-contained page adds weight | Keep to the structured parts (flow steps, classes) rather than full documents |
| T23 | Changing the map breaks its users | Additive change only; map suite must pass |
| T24 | Page tests depend on a browser not every machine has | Skip cleanly when it is missing; data tests always run |
| T25 | Feedback reopens the design | Keep refinements within the design; larger changes become new tasks |
| T26 | Docs drift from the scripts | Commands in SKILL.md are run as part of the check |

Open question carried into T15: how alt/else, opt and loop blocks are played ([goals](goals.md)).
