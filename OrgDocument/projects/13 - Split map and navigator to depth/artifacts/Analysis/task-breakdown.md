# Task Breakdown Structure

## Project Overview
- **Project**: PRJ-13 Split map and navigator to depth
- **Generated**: 2026-12-25
- **Tasks**: 15 (T01-T15), in 5 phases
- **Sources**: [requirements](requirements.md) R-001 to R-033, [goals](goals.md) SC-001 to SC-007
- **Estimates**: 27.71 person-days (PERT), about 8–17 hours at PRJ-12's pace; see [effort-estimates.md](effort-estimates.md)

## Phase Breakdown

### Phase 1 - Design

Settle with the owner how the per-level pages, their data and the Model navigation folder fit together.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T01](../../tasks/T01-per-level-design.md) | Design the per-level pages and the Model navigation folder | design | P0 | — | R-016, R-017, R-019, R-020, R-021, R-022, R-023, R-024, R-027, R-028, R-029, R-030 |

### Phase 2 - Per-Level Data and Build

Slice the map and scene data by level, write the shared files once, and build only the pages whose inputs changed. Starts after Phase 1 - Design.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T02](../../tasks/T02-per-level-map-data.md) | Build map data for one level | development | P0 | T01 | R-006, R-016, R-017, R-027 |
| [T03](../../tasks/T03-per-level-scene-data.md) | Build scene data for one level | development | P0 | T01 | R-007, R-017, R-021 |
| [T04](../../tasks/T04-shared-files.md) | Write the shared files once | development | P0 | T01 | R-019, R-020, R-030 |
| [T05](../../tasks/T05-incremental-build.md) | Build only the pages whose inputs changed | development | P0 | T02, T03, T04 | R-002, R-004, R-005, R-024, R-025, R-028, R-029 |

### Phase 3 - The Pages

Turn the map and navigator pages into per-level pages linked up, down and across, with the organization level at the root. Starts after Phase 2 - Per-Level Data and Build.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T06](../../tasks/T06-per-level-map-page.md) | Map page for one level | development | P0 | T02, T04 | R-008, R-009, R-013, R-015, R-016, R-023, R-027 |
| [T07](../../tasks/T07-per-level-navigator-page.md) | Navigator page for one level | development | P0 | T03, T04 | R-010, R-011, R-012, R-014, R-015, R-021, R-022, R-023 |
| [T08](../../tasks/T08-organization-level-pages.md) | Organization-level pages at the root | development | P1 | T06, T07 | R-017, R-018 |

### Phase 4 - Integration

Wire the build into the update workflow, link each model folder to its pages, and move this organization's pages out of the orgModel. Starts after Phase 3 - The Pages.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T09](../../tasks/T09-orgmodel-update-build.md) | edps-orgmodel-update runs the incremental build | integration | P1 | T05 | R-002, R-025 |
| [T10](../../tasks/T10-model-folder-links.md) | Link each model folder to its pages | integration | P1 | T01 | R-031, R-032, R-033 |
| [T11](../../tasks/T11-move-the-pages.md) | Build this organization's pages and retire the root pages | deployment | P1 | T05, T06, T07, T08 | R-004, R-005, R-018, R-028, R-029 |

### Phase 5 - Verify and Release

Test, measure against today's full rebuild, walk through with the owner, document and close. Starts after Phase 4 - Integration.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T12](../../tasks/T12-tests-and-gates.md) | Tests and gates for the per-level pages | testing | P0 | T05, T06, T07, T08 | R-012, R-019, R-020, R-024, R-028 |
| [T13](../../tasks/T13-measure-the-cost.md) | Measure the rebuild cost against a full rebuild | testing | P1 | T05 | R-001, R-003, R-026 |
| [T14](../../tasks/T14-owner-walkthrough.md) | Walk through the per-level pages with the owner | testing | P1 | T11, T12 | R-012, R-013, R-014, R-015 |
| [T15](../../tasks/T15-docs-and-closeout.md) | Document the per-level pages and close the project | documentation | P0 | T09, T10, T13, T14 | R-018, R-025, R-028 |

## Dependency Analysis

**Critical path** (from the estimates, [schedule](project-schedule.md)): T01 → T02 → T06 → T08 → T12 → T14 → T15

Parallel tracks: after the design (T01), the map data (T02), scene data (T03) and shared files (T04) run in parallel; the map page (T06) and navigator page (T07) run in parallel; the model-folder links (T10) need only the design; the update workflow (T09) and the cost measurement (T13) follow the build (T05). Estimates are in [effort-estimates.md](effort-estimates.md).

### Requirement Coverage

| Requirement | Tasks |
|---|---|
| R-001 | T13 |
| R-002 | T05, T09 |
| R-003 | T13 |
| R-004 | T05, T11 |
| R-005 | T05, T11 |
| R-006 | T02 |
| R-007 | T03 |
| R-008 | T06 |
| R-009 | T06 |
| R-010 | T07 |
| R-011 | T07 |
| R-012 | T07, T12, T14 |
| R-013 | T06, T14 |
| R-014 | T07, T14 |
| R-015 | T06, T07, T14 |
| R-016 | T01, T02, T06 |
| R-017 | T01, T02, T03, T08 |
| R-018 | T08, T11, T15 |
| R-019 | T01, T04, T12 |
| R-020 | T01, T04, T12 |
| R-021 | T01, T03, T07 |
| R-022 | T01, T07 |
| R-023 | T01, T06, T07 |
| R-024 | T01, T05, T12 |
| R-025 | T05, T09, T15 |
| R-026 | T13 |
| R-027 | T01, T02, T06 |
| R-028 | T01, T05, T11, T12, T15 |
| R-029 | T01, T05, T11 |
| R-030 | T01, T04 |
| R-031 | T10 |
| R-032 | T10 |
| R-033 | T10 |

## Risk Assessment

| Task | Risk | Mitigation |
|---|---|---|
| T01 | The design grows into a rewrite of both pages | Keep each page's current scene and rendering; change what data it is given and how it links |
| T02 | Level data misses relationships that cross levels | Relationships whose ends sit on different levels are listed with both homes and tested |
| T03 | Items carried across levels (written in a child, read in the parent) lose their link | Carry the item's entity and home, not the child's steps; tested |
| T04 | Browsers block local scripts loaded from another folder | Use classic script tags (not modules or fetch), which load from file://; checked in the browser tests |
| T05 | A missed input leaves a page out of date | Fingerprint every file the level's builders read; a test changes each input in turn |
| T06 | The whole-hierarchy features (level tabs, tree) no longer fit | Replace them with the breadcrumb and child boxes, as OQ-1 decided |
| T07 | Page reloads between levels feel less smooth than today's in-page switch | Small pages load fast from disk; keep the stage's layout identical across levels; checked in the walkthrough |
| T08 | The root navigator has no scene to play | Show the top processes as the starting choice, as T01 designs |
| T09 | Old instructions to rebuild the root pages remain elsewhere | Search the skills for the old page paths |
| T10 | Model folders created by hand miss the link | A check lists model folders whose main.md lacks it |
| T11 | A reference to the old pages is missed | Search the repository; only closed projects' records may keep them |
| T12 | Browser tests depend on a local browser | Skip cleanly without one, as today |
| T13 | The small orgModel shows little difference | The generated large orgModel carries the comparison |
| T14 | Feedback reopens the design | Keep refinements within the design; larger changes become new tasks |
| T15 | Docs drift from the scripts | Run the documented commands as part of the check |
