# Effort Estimates — PRJ-13 Split map and navigator to depth

**Generated**: 2026-12-25  
**Methods**: PERT three-point, complexity points, analogy with PRJ-12's tasks, risk review  
**Unit**: conventional person-days; the calibrated hours apply this team's recorded pace

## Summary

| Measure | Value |
|---|---|
| Expected effort (PERT) | 27.71 person-days |
| Range (optimistic – pessimistic) | 14.75 – 51.5 person-days |
| 80 % interval | 25.55 – 29.87 person-days |
| Critical path effort | 15.09 person-days (T01, T02, T06, T08, T12, T14, T15) |
| **Calibrated effort** | **about 8–17 hours**, likely within one to two calendar days plus the owner's reviews |

PRJ-12's navigator work (T12–T26) was estimated the same way at 34.88 person-days and took about 15 hours, recorded per task: 0.43 hours per estimated person-day, with single tasks between about 0.1 and 0.9. The calibrated range uses 0.3–0.6. The PERT figures stay the conventional basis the planning skills use; the calibrated hours are the better forecast for this team.

## Task Estimates

| Task | Title | O / M / P | Expected | Confidence | Calibrated | Analogy |
|---|---|---|---|---|---|---|
| T01 | Design the per-level pages and the Model navigation folder | 1 / 2 / 4 | 2.17 | 52 % | 0.7–1.3 h | PRJ-12 T15 (2.75 pd; about 1.5 h) |
| T02 | Build map data for one level | 1.5 / 2.5 / 5 | 2.75 | 64 % | 0.8–1.6 h | PRJ-12 T13 (3.92 pd; about 1.5 h) |
| T03 | Build scene data for one level | 1 / 2 / 4 | 2.17 | 84 % | 0.7–1.3 h | PRJ-12 T13 (3.92 pd; about 1.5 h) |
| T04 | Write the shared files once | 0.5 / 1 / 2.5 | 1.17 | 64 % | 0.4–0.7 h | — |
| T05 | Build only the pages whose inputs changed | 1.5 / 2.5 / 5 | 2.75 | 64 % | 0.8–1.6 h | — |
| T06 | Map page for one level | 2 / 3 / 6 | 3.33 | 64 % | 1.0–2.0 h | PRJ-12 T18 (3.33 pd; about 1 h) |
| T07 | Navigator page for one level | 1.5 / 2.5 / 5 | 2.75 | 76 % | 0.8–1.6 h | PRJ-12 T21 (2.75 pd; about 30 min) |
| T08 | Organization-level pages at the root | 1 / 1.5 / 3 | 1.67 | 76 % | 0.5–1.0 h | — |
| T09 | edps-orgmodel-update runs the incremental build | 0.25 / 0.5 / 1 | 0.54 | 96 % | 0.2–0.3 h | PRJ-12 T26 part (orgmodel-update 1.4.0) |
| T10 | Link each model folder to its pages | 0.5 / 1 / 2 | 1.08 | 84 % | 0.3–0.6 h | — |
| T11 | Build this organization's pages and retire the root pages | 0.5 / 1 / 2 | 1.08 | 84 % | 0.3–0.6 h | — |
| T12 | Tests and gates for the per-level pages | 1.5 / 2 / 4 | 2.25 | 84 % | 0.7–1.3 h | PRJ-12 T24 (2.25 pd; about 45 min) |
| T13 | Measure the rebuild cost against a full rebuild | 0.5 / 1 / 2 | 1.08 | 84 % | 0.3–0.6 h | — |
| T14 | Walk through the per-level pages with the owner | 0.5 / 1 / 3 | 1.25 | 52 % | 0.4–0.8 h | PRJ-12 T25 (1.83 pd; about 15 min plus the owner) |
| T15 | Document the per-level pages and close the project | 1 / 1.5 / 3 | 1.67 | 96 % | 0.5–1.0 h | PRJ-12 T26 (1.67 pd; about 30 min) |

## Rationale

- **T01**: Design note and mock built from the existing pages; the owner's review time is the main uncertainty.
- **T02**: Slices the existing map data by level; cross-level classes and relationships need a new reference form and a format version.
- **T03**: The scene builder already works per scene; the change is writing one level at a time and replacing child scenes with links.
- **T04**: Writing scripts and data as shared files is small; the risk is browsers' file:// rules, settled by using classic script tags.
- **T05**: New: inputs per level, fingerprints, removals, a hand-named rebuild, and a report; correctness of the input list is the hard part.
- **T06**: Reworks the map page around one level: child boxes, parent link, breadcrumb, cross-level cards; the hierarchy-wide features give way.
- **T07**: Stepping inside moves from an in-page switch to a page change with the return step in the address; tabs and links carried over.
- **T08**: Root pages for the organization: top processes and master data; the root navigator has no scene of its own.
- **T09**: One refresh step changes to the build command.
- **T10**: Three skills' main.md templates, the index writer, and a one-time pass over 14 folders.
- **T11**: Build for this organization, remove the two root pages, update about six live references.
- **T12**: Browser tests across pages, build tests, and both gates changed for pages that load shared files.
- **T13**: Baseline and incremental runs on two orgModels, one of them generated.
- **T14**: The owner's time; feedback may add small fixes.
- **T15**: Two SKILL.md files, catalogue, change summary, sign-off.
