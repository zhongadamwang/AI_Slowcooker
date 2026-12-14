# Project Plan — 10 - Building Skills Iteration 7

**Project ID**: PRJ-10  
**Archetype**: flat  
**Project Created**: 2026-12-13  
**Implementation Start**: 2026-12-13  
**Target Completion**: 2027-01-28 including a 3.63 day buffer (2027-01-22 without; holidays not deducted)  
**Status**: Complete  

## Executive Summary

Make the organization's own process models an accurate, complete and navigable description of how it works, covering how people and AI agent skills take a project from request to release and how the skills are built, so that newcomers, the skills and the org model map can all rely on it.

The work rebuilds model 01 around EDPS skill development with eight child models, folds UI prototyping into it (model 02 becomes a pointer), renames and models model 03 as Org Model Maintenance and Viewing, and ends with the checks and the owner's walkthrough of the org model map.

## Planning Artifacts

- [Accepted definition](artifacts/Source%20Materials/well-developed-orgmodel.md) — what a well-developed orgModel means, decisions D-1 to D-5
- [Requirements](artifacts/Analysis/requirements.md) — R-001 to R-046
- [Goals](artifacts/Analysis/goals.md) — SC-001 to SC-008
- [Task breakdown](artifacts/Analysis/task-breakdown.md) — 10 tasks in 4 phases
- [Effort estimates](artifacts/Analysis/effort-estimates.md) and [estimation confidence](artifacts/Analysis/estimation-confidence.md)
- [Schedule](artifacts/Analysis/project-schedule.md), [critical path](artifacts/Analysis/critical-path-analysis.md), [milestones](artifacts/Analysis/milestone-plan.md)
- [Task tracking](tasks/task-tracking.md)

## Project Phases

### Phase 1: Inventory & Target Structure
Map today's models onto the accepted structure and fix the target design before any model is changed.

**Tasks**: T01, T02  
**Expected effort**: 3.92 person-days  
**Deliverables**: artifacts/Analysis/model-inventory.md; artifacts/Analysis/target-structure.md

### Phase 2: Model 01
Rebuild model 01 around EDPS skill development and model its eight children.

**Tasks**: T03, T04, T05, T06  
**Expected effort**: 18.16 person-days  
**Deliverables**: Four child model folders under orgModel/01; Three child model folders under orgModel/01; orgModel/01 Design and Visualization branch; orgModel/01 top-level files; orgModel/01/01 to orgModel/01/08 child folders

### Phase 3: Models 02 and 03
Turn model 02 into a pointer and model 03 as Org Model Maintenance and Viewing.

**Tasks**: T07, T08  
**Expected effort**: 3.79 person-days  
**Deliverables**: Updated links; orgModel/02 pointer; orgModel/03 model files

### Phase 4: Validation & Sign-off
Check the whole tree and the map, then the owner's walkthrough.

**Tasks**: T09, T10  
**Expected effort**: 3.95 person-days  
**Deliverables**: Check reports; Final validation report; artifacts/Documentation/orgmodel-update-summary.md; artifacts/Testing/validation-report.md

## Milestones

| Milestone | Target | Depends On | Status |
|---|---|---|---|
| M1 Target structure agreed: Inventory done and the target structure reviewed by the owner | 2026-12-17 (day 3.92) | T01, T02 | ✅ Reached 2026-12-13 |
| M2 Model 01 top level rebuilt: Model 01 refocused with eight child folders; owner sees the map (early look) | 2026-12-22 (day 6.75) | T03 | ✅ Reached 2026-12-14 (work done 2026-12-13; owner saw the map at sign-off) |
| M3 Model 01 complete: All eight children of model 01 modeled to the definition of done | 2027-01-13 (day 22.08) | T04, T05, T06 | ✅ Reached 2026-12-13 |
| M4 Models 02 and 03 done: Model 02 is a pointer; model 03 renamed and modeled | 2027-01-18 (day 25.87) | T07, T08 | ✅ Reached 2026-12-13 |
| M5 Tree validated: All checks pass on the whole tree and the map | 2027-01-21 (day 28.7) | T09 | ✅ Reached 2026-12-13 |
| M6 Owner sign-off: Owner walks through the map and agrees it describes the organization | 2027-01-22 (day 29.82) | T10 | ✅ Reached 2026-12-14 |

## Schedule and Capacity

- **Total expected effort**: 29.82 person-days (80% interval 26.19 to 33.45; estimated without historical data, interval widened by 1.5).
- **Staffing**: one person at 100%, confirmed by the owner 2026-12-13.
- **Start date**: 2026-12-13. Calendar committed 2026-12-13: work started 2026-12-13; working days are Mon-Fri from Mon 2026-12-14, with public holidays (for example 25 Dec and 1 Jan) and leave not deducted. Finish 2027-01-22 without buffer, **2027-01-28 with buffer**.
- **Duration**: 29.82 working days of work plus a 3.63 day buffer (1.28 x project standard deviation x 1.5 widening (about 90% one-sided), because with one person the whole project is one chain).
- **Critical path**: T01 → T02 → T03 → T06 → T07 → T09 → T10, 18.15 days with unlimited people. With one person every task is on one chain.
- **Faster option** (not applied): a second modeler on T04, T05 and T08 while T06 runs brings the work to about 18.15 days plus buffer.

## Risk Management

| Risk | Task | Mitigation |
|---|---|---|
| The Design and Visualization branch (15 skills) needs more children than expected | T06 | Decide its children in T02; re-estimate after T01's counts |
| A skill rejects a pointer-only model 02 folder | T07 | Check the skills on the pointer early; raise a change request, do not change the skill (R-042) |
| documentation-automation stubs overwrite hand-written content | T03 | Follow orgmodel-update's EDPS-Hierarchy Guard |
| The owner's walkthrough asks for structural changes late | T10 | Early map review at M2 |
| Open questions (depth limit, enough cross-model relationships, newcomer test) affect done-ness | T02, T09, T10 | Raise them at M1 |

## Changelog

- 2026-12-13: Project created (flat, solo).
- 2026-12-13: Owner accepted the definition of a well-developed orgModel and decisions D-1 to D-5; 46 requirements ingested.
- 2026-12-13: Goals (SC-001 to SC-008) extracted and 10 tasks derived in 4 phases.
- 2026-12-13: Effort estimated (29.82 person-days) and schedule built (33.45 working days with buffer, one person, start uncommitted). Status → Planned.
- 2026-12-13: Owner: "Start now, one person full time". plan-buildschedule re-run to add calendar dates (finish 2027-01-28 with buffer). Status Planned → In Progress; T01 started.
- 2026-12-13: T01 completed (model inventory). Finding F-1 (model 02's domain model is read by three skills) goes to the M1 review.
- 2026-12-13: F-1 decided by the owner (DD-001: model 02 keeps its domain model; R-011 clarified). T02 completed: target structure and DD-002 to DD-005. M1 waits on the owner's review.
- 2026-12-13: M1 reached: owner approved the target structure and all four review points (DD-006). T03 started.
- 2026-12-13: T03 completed: model 01 rebuilt as the EDPS Skill Development Process with eight software-typed child folders (stubs). Next T06.
- 2026-12-13: SKILL-CHG-001 implemented (owner chose option A): two org-model-map tests no longer depend on model 01's wording, and sub-model names stay inside their box. Suite 102/102.
- 2026-12-13: T06 completed: Design and Visualization (05) with three children, model 02's UI prototyping folded in. Map: 15 models on 4 levels, 0 warnings. Finding for T09: model-validatealignment expects use-case models in software boundaries. Next T04.
- 2026-12-13: T04 completed: children 01 to 04 written in full. Map: 35 entities, 0 warnings. One map test fails on the name "GitHub Issue" (SKILL-CHG-001 addendum, waiting for the owner). Next T05.
- 2026-12-13: SKILL-CHG-001 addendum implemented (owner approved): the map's words test accepts names like "GitHub Issue". Suite 102/102.
- 2026-12-13: T05 completed: children 06 to 08 written in full; model 01 complete (M3 criteria met). Map: 45 entities all with a class, 0 warnings; suite 102/102. Next T07.
- 2026-12-13: T07 work done: model 02 is a pointer (domain model and vocabulary kept, DD-001); PRJ-06 links reworded. One criterion open: 146 older broken links elsewhere in OrgDocument (none added, none in the orgModel); owner to decide.
- 2026-12-13: T07 completed: owner narrowed its link check to the orgModel and links into model 02 (DD-007). Next T08.
- 2026-12-13: T08 completed: model 03 renamed Org Model Maintenance and Viewing and modeled at one level. M4 reached. Next T09.
- 2026-12-13: T09 checks run. HV-2 fixed in 11 children (DD-008); use-case models recorded for later (DD-009); one VR-1 finding recorded as SKILL-CHG-002, waiting for the owner.
- 2026-12-13: T09 completed: owner accepted the VR-1 exception (SKILL-CHG-002, option A). M5 reached. Next T10.
- 2026-12-13: T10 prepared: map rebuilt, walkthrough route and orgmodel-update-summary.md written; waiting for the owner's walkthrough and sign-off.
- 2026-12-14: T10 completed: owner signed off on the map, no changes asked. M2 and M6 reached. All 10 tasks done; project status left for the owner to change.
- 2026-12-14: Owner: "Mark PRJ-10 Complete". Status In Progress → Complete, ahead of the planned finish (2027-01-28 with buffer).
