# Project Plan — 08 - Building Network diagram graph

**Project ID**: PRJ-08  
**Archetype**: standard  
**Collaboration Mode**: Solo  
**Project Created**: 2026-12-09  
**Implementation Start**: 2026-12-10  
**Target Completion**: 2027-02-15 with buffer (2027-02-09 without); 47.47 working days for one person (43.38 + 4.09 buffer), holidays not deducted  
**Status**: Complete — 2026-12-14 (all 16 tasks done)

## Executive Summary

Help people understand how the Org models fit together by letting them explore the model hierarchy, boundaries and cross-boundary relationships in an engaging, easy-to-use web page that stays in step with the Org model document.

The product is the **Org Model Map**: a web page with a model tree beside a relationship view. Users select a model to focus it, open a business entity to see its properties, and select a link between boundaries to highlight both boundaries. The page is built from the orgModel: the model tree from each process's `hierarchy-metadata.json`, boundaries and business entities from `collaboration.md`, and properties and relationships from `domain-model.md` (see [design-decisions.md](artifacts/Analysis/design-decisions.md)).

Part of the work extends the EDPS skills: `hierarchy-metadata.json` gains the model information the map needs (schema 1.3), and `hierarchy-management` gains a build/refresh step so the file exists for every orgModel process and stays current.

## Planning Artifacts
- [requirements.md](artifacts/Analysis/requirements.md) — 21 requirements and open questions
- [goals.md](artifacts/Analysis/goals.md) — business goal and success criteria SC-001 to SC-008
- [domain-concepts.md](artifacts/Analysis/domain-concepts.md) and [domain-alignment.md](artifacts/Analysis/domain-alignment.md) — domain model and its fit with the orgModel
- [design-decisions.md](artifacts/Analysis/design-decisions.md) — decisions DD-001 to DD-005 and the hierarchy-metadata.json gap analysis
- [task-breakdown.md](artifacts/Analysis/task-breakdown.md) — 16 tasks with acceptance criteria
- [effort-estimates.md](artifacts/Analysis/effort-estimates.md) and [estimation-confidence.md](artifacts/Analysis/estimation-confidence.md) — estimates and their assumptions
- [project-schedule.md](artifacts/Analysis/project-schedule.md), [critical-path-analysis.md](artifacts/Analysis/critical-path-analysis.md), [milestone-plan.md](artifacts/Analysis/milestone-plan.md) — schedule, critical path, milestones
- [tasks/task-tracking.md](tasks/task-tracking.md) — progress tracking

## Project Phases

### Phase 1: Decisions & Data Foundation
Settle the remaining open questions and make hierarchy-metadata.json carry everything the map needs (DD-004, gaps G-01 to G-07).

**Tasks**: T01, T02, T03, T04, T05  
**Expected effort**: 13.1 person-days  
**Working days (one person)**: 0.0 – 13.1 (2026-12-10 → 2026-12-29)  
**Deliverables**: Updated design-decisions.md; Updated requirements.md / goals.md open-question status; hierarchy-metadata-schema.md v1.3; Updated hierarchy-management SKILL.md; Build/refresh script and tests; Updated SKILL.md files and tests for the affected skills; hierarchy-metadata.json per orgModel process; orgModel index; Entity/class mismatch report

### Phase 2: Map Data & Design
Turn the orgModel into one map data file and design how the map looks and behaves.

**Tasks**: T06, T07, T08  
**Expected effort**: 9.0 person-days  
**Working days (one person)**: 13.1 – 22.1 (2026-12-29 → 2027-01-11)  
**Deliverables**: Map data format specification; Builder script and tests; Generated map data file; Interaction and visual design notes; Clickable mockup; Walkthrough feedback

### Phase 3: Map Web Page
Build the two views and the progressive exploration on the web page.

**Tasks**: T09, T10, T11, T12, T13  
**Expected effort**: 16.36 person-days  
**Working days (one person)**: 22.1 – 38.46 (2027-01-11 → 2027-02-02)  
**Deliverables**: Web page with hierarchy view; Relationship view; Focus and exploration behaviour; Properties panel; Cross-boundary highlighting; Polished page

### Phase 4: Maintenance, Validation & Release
Make updates a routine step, validate against the real orgModel, and document the map.

**Tasks**: T14, T15, T16  
**Expected effort**: 4.92 person-days  
**Working days (one person)**: 38.46 – 43.38 (2027-02-02 → 2027-02-09)  
**Deliverables**: Update script or command; Update instructions; Validation report; Guide in artifacts/Documentation

## Milestones

| Milestone | Target date | Working day (one person) | Depends On | Status |
|---|---|---|---|---|
| M1 Open questions settled | 2026-12-11 | 1.12 | T01 | Reached 2026-12-10 |
| M2 Metadata foundation ready | 2026-12-29 | 13.1 | T02, T03, T04, T05 | Reached 2026-12-10 |
| M3 Map design approved | 2027-01-05 | 18.77 | T06, T08 ; M1, M2 | Reached 2026-12-11 |
| M4 Map data available | 2027-01-11 | 22.1 | T07 ; M2, M3 | Reached 2026-12-11 |
| M5 Map explorable end to end | 2027-01-28 | 35.66 | T09, T10, T11, T12 ; M3, M4 | Reached 2026-12-11 |
| M6 Release | 2027-02-09 | 43.38 | T13, T14, T15, T16 ; M2, M4, M5 | Reached 2026-12-14 |

Review points for the project owner: **M1** (confirm answers to OQ-2 to OQ-5), **M3** (approve the mockup), **M6** (accept the validation report). Criteria are in [milestone-plan.md](artifacts/Analysis/milestone-plan.md).

## Schedule and Capacity

- **Total expected effort**: 43.38 person-days (80% range 39.28–47.48; 95% range 37.11–49.65)
- **Contingency**: 4.09 working-day project buffer, sized from estimate uncertainty
- **Staffing**: one person at 100% — *assumption, not confirmed*
- **Start date**: 2026-12-10 (agreed at kickoff); Mon–Fri working days, public holidays and leave not deducted, so late-December days off push every later date out one for one
- **Duration**: 47.47 working days for one person including buffer; 28.34 working days with two people (not planned)
- **Critical path**: T02 → T03 → T05 → T07 → T10 → T11 → T12 → T13 → T15 (28.34 working days with unlimited parallel work); with one person every task is on the critical chain
- **Estimate basis**: PERT with risk multipliers, no historical actuals; earlier AI-assisted projects finished far faster than their estimates, so record actual effort as tasks finish and recalibrate

## Risk Management

| Risk | Affects | Mitigation |
|---|---|---|
| Open questions (related models, shared selection, quality checks, page update) stay unresolved | T06, T08, T11, T13, T14 | Settle them first in T01 and review at M1 |
| Parsing Mermaid box blocks and class diagrams from Markdown is fragile | T03, T07 | Reuse diagram-generatecollaboration conventions; test against every existing diagram |
| Schema 1.3 changes break other skills | T04 | Keep new fields optional; run integration-testing after each skill change |
| Entity names in collaboration diagrams do not match domain-model class names | T05, T07, T12 | Mismatch report in T05 with a decision per entity |
| Relationship view gets cluttered on large diagrams | T10, T11 | Layout rules from T08; test on the largest diagram |
| Game-like polish grows without end | T08, T13 | Limit to the effects agreed in T08 and checks agreed in T01 |
| Estimates are uncalibrated | All | Record actual effort per task; re-estimate after T01 and T03 |

## Changelog
- 2026-12-09: Project initialized (project-document-management).
- 2026-12-10: Plan written from task-breakdown.json, effort-estimates.json and project-schedule.json after requirements, goals, domain analysis and design decisions DD-001 to DD-005. Start date and staffing left uncommitted.
- 2026-12-10: Kickoff. Start date set to 2026-12-10; plan-buildschedule re-run to add calendar dates (finish 2027-02-15 with buffer). Status Planned → In Progress. T01 completed the same day: OQ-2 to OQ-5 and the delivery form settled as DD-006 to DD-009; M1 reached.
- 2026-12-10: T02 completed: hierarchy-metadata.json schema 1.3 (box_boundary, box_boundaries, domain_class, box_boundary_count, root convention) with a validator and unit tests in hierarchy-management/scripts.
- 2026-12-10: T03 completed: build/refresh operation (build_metadata.py, --op refresh) in hierarchy-management, tested on fixtures and on every orgModel process. Estimates are running far above actuals; re-estimate after Phase 1 as the risk table says.
- 2026-12-10: T05 completed: hierarchy-metadata.json for orgModel processes 01–03, orgModel hierarchy-index.json (build_metadata.py --index), entity/class mismatch report (2 linked, 10 recorded); Dev label unified in process 01.
- 2026-12-10: T04 completed and M2 reached: hierarchy-validation rule HX-6 (box boundary consistency, script and tests); orgmodel-update guard now triggers on a recorded decomposition, not on the file alone, and both orgmodel-update and documentation-automation refresh the metadata after writing a collaboration.md; edps-compliance HR-6 uses build_metadata.py --check; change-impact-analysis accepts 1.3. Phase 1 done in one day against 13.1 planned working days, so the remaining estimates should be revisited (plan-estimateeffort).
- 2026-12-10: T06 completed: map data format 1.0 (artifacts/Documentation/map-data-format.md). Finding for T08: today's orgModel yields no entity-to-entity relationship lines, only single-ended ones.
- 2026-12-10: T08 started: design notes, rich sample data and a clickable single-file mockup (artifacts/Documentation/map-design.md, mockup/). Model `boundary` added to map data format 1.0. T08 stays In Progress until the owner's M3 walkthrough is logged.
- 2026-12-10: T07 completed: the map data builder became the org-model-map skill (S42), with a format checker, tests and a gate; real orgModel data built and valid.
- 2026-12-11: M3 walkthrough round 1: 8 Keep, 2 Change, R-019 failed. SCOPE-CHG-001 (DD-010 Organisation model at Level 0; DD-011 focused-model view) applied: map data format 2.0, builder, sample data and mockup revised. M3 waits for round 2.
- 2026-12-11: Walkthrough round 2: I-1 and I-2 Keep, R-019 Pass. T08 completed and M3 reached (planned 2027-01-05). M4 reached the same day: its last dependency was M3, and the format 2.0 map data from T07 is valid (planned 2027-01-11). SCOPE-CHG-001 implemented.
- 2026-12-11: T10 completed: the map page (single HTML file built by org-model-map's build_map_page.py) draws every level's bubbles, boxes, entities, submodels and lines.
- 2026-12-11: T09 completed: the model tree beside the relationship view, sharing one selection with it (DD-007).
- 2026-12-11: T11 completed: selecting a model focuses it with named rings for its parent, siblings and related branches (DD-011); navigation by ring, submodel, tree, level tab and Esc.
- 2026-12-11: T12 completed: entity cards with their class attributes; selecting a line lists its relationships and highlights exactly the boxes it crosses.
- 2026-12-11: M5 reached (planned 2027-01-28). At the owner's request the real orgModel got an example relationship between two business entities in different boxes (HierarchyMetadata --> OrgModel in process 01's domain model), so highlighting was checked on real data.
- 2026-12-11: Tested with the eService Express sample models from another repo (artifacts/Sample Data/test-orgModel); DD-012: lines join business entities only.
- 2026-12-11: Paused (On Hold) after T12 to fix a critical issue in the EDPS skill system first. 12 of 16 tasks done, M1–M5 reached. Resume at T13.
- 2026-12-12 (on hold): DD-013: the map takes model names from hierarchy-index.json (index 1.1 lists every sub-model's name), after PRJ-09 named model folders by number only. org-model-map and hierarchy-management updated; test map page rebuilt. Status unchanged.
- 2026-12-12: Resumed (In Progress) on branch fix-model-hierarchy-naming, where PRJ-09 renamed model folders to number-only. org-model-map tests and the suite pass. The pause lasted one working day, so the schedule was not re-run. T13 started.
- 2026-12-13: T14 started: `build_map_page.py --refresh` refreshes the hierarchy metadata and rebuilds the page in one command; demonstrated by a test that adds an entity. The owner's run of it is checked at M6 (DD-009).
- 2026-12-13: T13 completed: the owner walked through the page and signed off R-017 to R-019 for the current modeling specifications. Phase 3 done.
- 2026-12-13: T16 started: user and maintainer guide written (artifacts/Documentation/org-model-map-guide.md) and its maintainer steps followed in a fresh copy. Owner review open.
- 2026-12-13: T15 started: validation report drafted (artifacts/Testing/validation-report.md). SC-001 to SC-007 pass; SC-008 waits for the owner's run of the update step. No failures.
- 2026-12-13 (on hold): The owner found the real orgModel underdeveloped and put the project on hold while PRJ-10 improves it. Status In Progress → On Hold. T14–T16 still wait on the two owner checks; re-run plan-buildschedule before resuming.
- 2026-12-14: Resumed at the owner's request after PRJ-10 completed. Status On Hold → In Progress. Schedule not re-run: the pause was one working day and the remaining work is two owner checks, so the forecast (2027-02-09, 2027-02-15 with buffer) is not at risk. Map re-checked on the improved orgModel (validation report); the guide's update step now builds the page at OrgDocument/orgModel/org-model-map.html.
- 2026-12-14: T14 completed: the owner ran the update step and found the map right; SC-008 and R-021 pass. Left: the guide review (T16), then M6.
- 2026-12-14: Owner reviewed the guide's user section ("fine"). T15 and T16 completed; validation report final; M6 reached. All 16 tasks done; project status left for the owner to change.
- 2026-12-14: Owner: "Mark PRJ-08 Complete". Status In Progress → Complete, ahead of the planned finish (2027-02-09; 2027-02-15 with buffer).
