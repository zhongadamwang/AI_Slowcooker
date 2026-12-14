# Project Plan — 09 - Building Skills Iteration 6

**Project ID**: PRJ-09  
**Archetype**: flat  
**Collaboration Mode**: Solo  
**Project Created**: 2026-12-11  
**Implementation Start**: Uncommitted  
**Target Completion**: 21.61 working days for one person (19.08 + 2.53 buffer); 2027-01-11 if started 2026-12-11, holidays not deducted  
**Status**: Complete

## Executive Summary

Keep the organisation's model documents usable on Windows as model hierarchies grow deeper, by switching to short index-only model folder names without losing information, and bring the existing documents, the skills and older document trees onto the new naming.

Model folders are named today as `[NN] - [Process Name]` (processes) and `[NN]-[Name]Boundary` (sub-models). Each sub-model level adds about 25 characters, so the 260-character Windows path limit is reached after about 5 levels. The fix names every model folder by its two-digit index only (`01`, `02`, …) and keeps the model's name in its `main.md` and in `hierarchy-metadata.json`, with a generated number-to-name index for readers. Project folders keep their names. The skills that create or read model folders are updated, OrgDocument is converted, and `migration-tools` gains a conversion for trees made with earlier skill versions (see [design-decisions.md](artifacts/Analysis/design-decisions.md)).

## Planning Artifacts
- [model-folder-naming-issue.md](artifacts/Source%20Materials/model-folder-naming-issue.md) — the owner's description of the issue
- [design-decisions.md](artifacts/Analysis/design-decisions.md) — decisions DD-001 to DD-006 and the first survey
- [requirements.md](artifacts/Analysis/requirements.md) — 17 requirements
- [goals.md](artifacts/Analysis/goals.md) — business goal and success criteria SC-001 to SC-007
- [task-breakdown.md](artifacts/Analysis/task-breakdown.md) — 9 tasks with acceptance criteria
- [effort-estimates.md](artifacts/Analysis/effort-estimates.md) and [estimation-confidence.md](artifacts/Analysis/estimation-confidence.md) — estimates and their assumptions
- [project-schedule.md](artifacts/Analysis/project-schedule.md), [critical-path-analysis.md](artifacts/Analysis/critical-path-analysis.md), [milestone-plan.md](artifacts/Analysis/milestone-plan.md) — schedule, critical path, milestones
- [tasks/task-tracking.md](tasks/task-tracking.md) — progress tracking

## Project Phases

### Phase 1: Inventory & Convention
Find every place that depends on model folder names and fix the new convention in detail.

**Tasks**: T01, T02  
**Expected effort**: 2.83 person-days  
**Working days (one person)**: 0.0 – 2.83  
**Deliverables**: artifacts/Analysis/inventory.md; artifacts/Analysis/naming-convention.md

### Phase 2: Skills
Update the skills that create, read or refer to model folders, and add the path-length check.

**Tasks**: T03, T04, T05  
**Expected effort**: 8.0 person-days  
**Working days (one person)**: 2.83 – 10.83  
**Deliverables**: Updated hierarchy-management skill and tests; Updated skills; Integration suite report; Path-length rule and tests in hierarchy-validation

### Phase 3: Conversion
Extend migration-tools to convert older trees, then convert OrgDocument with it.

**Tasks**: T06, T07  
**Expected effort**: 5.58 person-days  
**Working days (one person)**: 10.83 – 16.41  
**Deliverables**: Conversion mode in migration-tools, with tests and documentation; Converted OrgDocument; Conversion report in artifacts/Testing

### Phase 4: Validation & Release
Check the whole result end to end and document it for people converting their own trees.

**Tasks**: T08, T09  
**Expected effort**: 2.67 person-days  
**Working days (one person)**: 16.41 – 19.08  
**Deliverables**: artifacts/Testing/validation-report.md; artifacts/Documentation/conversion-guide.md; Release notes

## Milestones

| Milestone | Working day (one person) | Date if started 2026-12-11 | Tasks | Status |
|---|---|---|---|---|
| M1 Convention agreed | 2.83 | 2026-12-15 | T01, T02 | Reached 2026-12-11 |
| M2 Skills updated | 10.83 | 2026-12-25 | T03, T04, T05 | Reached 2026-12-11 |
| M3 Converter ready | 14.66 | 2026-12-31 | T06 | Reached 2026-12-11 |
| M4 OrgDocument converted | 16.41 | 2027-01-04 | T07 | Reached 2026-12-11 — owner review |
| M5 Release | 19.08 | 2027-01-07 | T08, T09 | Reached 2026-12-11 — owner review |

Review points for the project owner: **M1** (inventory and naming convention, before any skill changes), **M4** (converted OrgDocument), **M5** (validation report). Criteria are in [milestone-plan.md](artifacts/Analysis/milestone-plan.md).

## Schedule and Capacity

- **Total expected effort**: 19.08 person-days (80% range 16.54–21.62; 95% range 15.19–22.97)
- **Contingency**: 2.53 working-day project buffer, sized from estimate uncertainty
- **Staffing**: one person at 100% — *assumption, not confirmed*
- **Start date**: *uncommitted*; dates shown assume a start on 2026-12-11, Mon–Fri working days, with public holidays and leave not deducted
- **Duration**: 21.61 working days for one person including buffer; 14.58 working days with two people (not planned)
- **Critical path**: T01 → T02 → T03 → T06 → T07 → T08 → T09 (14.58 working days with unlimited parallel work); T04 is near-critical with 0.33 days of slack
- **Estimate basis**: PERT with risk multipliers, no historical actuals; PRJ-08's AI-assisted tasks finished far faster than their estimates, so record actual effort as tasks finish and recalibrate

## Risk Management

| Risk | Affects | Mitigation |
|---|---|---|
| A place that depends on folder names is missed and breaks after the rename | T01, T04, T07 | Search by several patterns in T01; repeat the search after T07; resolve every link in T08 |
| Some information is carried only by a folder name (R-004 assumption is wrong) | T02, T06 | Verify in T01; close each gap in the convention (T02) before conversion |
| The converter rewrites links wrongly or misses unusual link forms | T06, T07 | Preview first; check that every link resolves and every model name survives; apply is idempotent |
| org-model-map ids or labels change and PRJ-08's pages break | T04, T08 | Take ids from metadata, not folder names; rebuild PRJ-08's pages and compare counts in T08 |
| This branch carries PRJ-08's unmerged work; PRJ-08 later resumes on the new naming | T07 | Convert on this branch so PRJ-08 resumes from the converted tree |
| A two-digit folder name clashes with another folder (e.g. the untracked `01 - Skill Development Process 2`) | T01, T07 | List clashes in T01; resolve before converting |
| Estimates are uncalibrated | All | Record actual effort per task; re-estimate after T01 |

## Changelog
- 2026-12-11: Project initialized (project-document-management).
- 2026-12-11: Issue described by the owner; decisions DD-001 to DD-006 taken.
- 2026-12-11: Plan written from task-breakdown.json, effort-estimates.json and project-schedule.json after requirements (17) and goals. Start date and staffing left uncommitted. Status Initialized → Planned.
- 2026-12-11: DD-007 to DD-009 decided after the inventory (links-only fix for finished records, index-only example trees, empty folder deleted).
- 2026-12-11: T01 completed: inventory.md (4 scripts, 1 gate, 30 skill documents, 35 OrgDocument files linking into model folders; R-004 holds with gaps G-1 to G-5). Status Planned → In Progress.
- 2026-12-11: T02 completed: naming-convention.md (closes G-1 to G-5; path rule: 80 characters inside a model folder; schema stays 1.3). M1 awaits the owner's review.
- 2026-12-11: M1 reached. The owner approved the inventory and the naming convention with one change: the 10-level figure is a capacity target, not a limit (DD-010, R-018; T03 and T05 each gained an acceptance criterion).
- 2026-12-11: T03 completed: hierarchy-management 2.0.0 builds index-only trees, reports old-named folders instead of building them, writes both hierarchy indexes, takes names from main.md headings, has no depth limit; gate 1.1.0. Real orgModel stays unconverted until T07.
- 2026-12-11: T04 completed: all other skills, examples and fixtures use index-only folders; model-validatealignment's id fallback uses the boundary path. 4 links to real orgModel folders are left for T07.
- 2026-12-11: T05 completed: hierarchy-validation HN-5 Path Length (check_path_length.py) with no depth limit. M2 Skills updated reached. PRJ-08's sample tree fails HN-5 until T07 converts it.
- 2026-12-11: T06 completed: migration-tools convert_naming.py (preview, apply with checks); dry run on a copy of OrgDocument passes all checks and keeps map ids. M3 Converter ready reached.
- 2026-12-11: T07 completed: OrgDocument converted (orgModel and PRJ-08 sample); no link broke, all names kept, HN-5 passes. M4 OrgDocument converted reached (owner review point).
- 2026-12-11: T08 completed: all seven success criteria pass (validation-report.md); gates identical before and after on projects 01–08; 10 levels fit in 226 characters.
- 2026-12-11: T09 completed: conversion guide, release notes, guide walkthrough on the pre-PRJ-09 repository. M5 Release reached (owner review point). All 9 tasks done; Status In Progress → Complete.
- 2026-12-12: SCOPE-CHG-001 (after completion): use-case scripts named `UC-[###].md` (DD-011) because the owner's new PRJ-08 sample failed HN-5. Skills, examples, fixtures and migration-tools updated; sample tree converted; HN-5 passes. Status stays Complete.
- 2026-12-13: SCOPE-CHG-002 (after completion): skill folders hold no run output (DD-012). `run_fixtures.py` writes reports only with `--out`, outside the skill; the 10 committed `generated-report` files removed; rule added to the skills README. Status stays Complete.
