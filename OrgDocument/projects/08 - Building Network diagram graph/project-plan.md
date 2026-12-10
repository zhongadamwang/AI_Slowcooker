# Project Plan — 08 - Building Network diagram graph

**Project ID**: PRJ-08  
**Archetype**: standard  
**Collaboration Mode**: Solo  
**Project Created**: 2026-12-09  
**Implementation Start**: Uncommitted (no start date agreed)  
**Target Completion**: 47.47 working days after start for one person (43.38 + 4.09 buffer); no calendar date until a start date is set  
**Status**: Planned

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
**Working days (one person)**: 0.0 – 13.1  
**Deliverables**: Updated design-decisions.md; Updated requirements.md / goals.md open-question status; hierarchy-metadata-schema.md v1.3; Updated hierarchy-management SKILL.md; Build/refresh script and tests; Updated SKILL.md files and tests for the affected skills; hierarchy-metadata.json per orgModel process; orgModel index; Entity/class mismatch report

### Phase 2: Map Data & Design
Turn the orgModel into one map data file and design how the map looks and behaves.

**Tasks**: T06, T07, T08  
**Expected effort**: 9.0 person-days  
**Working days (one person)**: 13.1 – 22.1  
**Deliverables**: Map data format specification; Builder script and tests; Generated map data file; Interaction and visual design notes; Clickable mockup; Walkthrough feedback

### Phase 3: Map Web Page
Build the two views and the progressive exploration on the web page.

**Tasks**: T09, T10, T11, T12, T13  
**Expected effort**: 16.36 person-days  
**Working days (one person)**: 22.1 – 38.46  
**Deliverables**: Web page with hierarchy view; Relationship view; Focus and exploration behaviour; Properties panel; Cross-boundary highlighting; Polished page

### Phase 4: Maintenance, Validation & Release
Make updates a routine step, validate against the real orgModel, and document the map.

**Tasks**: T14, T15, T16  
**Expected effort**: 4.92 person-days  
**Working days (one person)**: 38.46 – 43.38  
**Deliverables**: Update script or command; Update instructions; Validation report; Guide in artifacts/Documentation

## Milestones

| Milestone | Target (working day, one person) | Depends On | Status |
|---|---|---|---|
| M1 Open questions settled | 1.12 | T01 | Not reached |
| M2 Metadata foundation ready | 13.1 | T02, T03, T04, T05 | Not reached |
| M3 Map design approved | 18.77 | T06, T08 ; M1, M2 | Not reached |
| M4 Map data available | 22.1 | T07 ; M2, M3 | Not reached |
| M5 Map explorable end to end | 35.66 | T09, T10, T11, T12 ; M3, M4 | Not reached |
| M6 Release | 43.38 | T13, T14, T15, T16 ; M2, M4, M5 | Not reached |

Review points for the project owner: **M1** (confirm answers to OQ-2 to OQ-5), **M3** (approve the mockup), **M6** (accept the validation report). Criteria are in [milestone-plan.md](artifacts/Analysis/milestone-plan.md).

## Schedule and Capacity

- **Total expected effort**: 43.38 person-days (80% range 39.28–47.48; 95% range 37.11–49.65)
- **Contingency**: 4.09 working-day project buffer, sized from estimate uncertainty
- **Staffing**: one person at 100% — *assumption, not confirmed*
- **Start date**: *uncommitted*; all times are working days from the start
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
