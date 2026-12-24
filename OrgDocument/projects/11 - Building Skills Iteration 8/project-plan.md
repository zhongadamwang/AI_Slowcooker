# Project Plan — 11 - Building Skills Iteration 8

**Project ID**: PRJ-11  
**Archetype**: flat  
**Project Created**: 2026-12-14  
**Implementation Start**: 2026-12-14 (owner asked to start; staffing and working calendar still unconfirmed)  
**Target Completion**: 29.48 working days after the start, including a 2.9-day buffer (26.58 without); dates uncommitted  
**Status**: Complete  

## Executive Summary

Fix decomposition allocation in the EDPS skills (SKILL-REQ-001). Every control in every model gets a recorded decomposition decision, every business class gets an owner and is carried down into sub-models, and the validation and compliance checks report missing work instead of scoring a partial model 100%. Then this branch's orgModel is brought to full coverage: 46 of its 57 controls have no decision today.

## Planning Artifacts

- [Requirements](artifacts/Analysis/requirements.md) — R-001 to R-053, with acceptance on this branch's orgModel
- [Goals](artifacts/Analysis/goals.md) — SC-001 to SC-010
- [Task breakdown](artifacts/Analysis/task-breakdown.md) — 15 tasks in 5 phases
- [Effort estimates](artifacts/Analysis/effort-estimates.md) and [estimation confidence](artifacts/Analysis/estimation-confidence.md)
- [Schedule](artifacts/Analysis/project-schedule.md), [critical path](artifacts/Analysis/critical-path-analysis.md) and [milestones](artifacts/Analysis/milestone-plan.md)
- [Task tracking](tasks/task-tracking.md)

## Project Phases

### Phase 1: Metadata and Scripts

Add dispositions and ownership to the metadata schema and build_metadata.py, with the backfill preview.

**Tasks**: T01, T02, T03  
**Expected effort**: 5.93 person-days  
**Deliverables**: `.github/skills/edps-hierarchy-management/references/build-refresh.md`; `.github/skills/edps-hierarchy-management/references/hierarchy-metadata-schema.md`; `.github/skills/edps-hierarchy-management/scripts/build_metadata.py`; `.github/skills/edps-hierarchy-management/scripts/metadata_schema.py`; `.github/skills/edps-hierarchy-management/scripts/test_build_metadata.py`; `.github/skills/edps-hierarchy-management/scripts/test_metadata_schema.py`

### Phase 2: Skill Instructions

Change what hierarchy-management, documentation-automation, orgmodel-update and diagram-generatecollaboration tell the user and agent to do.

**Tasks**: T04, T05, T06  
**Expected effort**: 3.63 person-days  
**Deliverables**: `.github/skills/edps-diagram-generatecollaboration/references/stereotype-classification.md`; `.github/skills/edps-documentation-automation/SKILL.md`; `.github/skills/edps-hierarchy-management/SKILL.md`; `.github/skills/edps-hierarchy-management/references/decomposition-patterns.md`; `.github/skills/edps-hierarchy-management/references/navigation.md`; `.github/skills/edps-hierarchy-management/references/scale-management.md`; `.github/skills/edps-orgmodel-update/SKILL.md`

### Phase 3: Checks, Gates and Consumers

Add the HC and HE rules, the compliance changes, the S10 gate, the navigator, the map and the lint.

**Tasks**: T07, T08, T09, T10  
**Expected effort**: 8.26 person-days  
**Deliverables**: `.github/skills/edps-compliance/SKILL.md`; `.github/skills/edps-skill-navigator/SKILL.md`; `.github/skills/edps-workflow-orchestrator/scripts/run_gate.py`; `.github/skills/edps-hierarchy-management/gate.json`; `.github/skills/edps-hierarchy-validation/SKILL.md`; `.github/skills/edps-hierarchy-validation/scripts/check_decomposition_coverage.py`; `.github/skills/edps-hierarchy-validation/scripts/test_check_decomposition_coverage.py`; `.github/skills/edps-integration-testing/scripts/run_suite.py`; `.github/skills/edps-org-model-map/assets/map-scene.js`; `.github/skills/edps-org-model-map/references/map-data-format.md`; `.github/skills/edps-org-model-map/scripts/build_map_data.py`

### Phase 4: Acceptance Before Remediation

Show on this branch's unchanged orgModel that the new checks report the missing work.

**Tasks**: T11  
**Expected effort**: 1.13 person-days  
**Deliverables**: `artifacts/Testing/acceptance-before-remediation.md`

### Phase 5: Model Remediation and Close

Record the owner's decisions in this branch's orgModel, recheck it, and close.

**Tasks**: T12, T13, T14, T15  
**Expected effort**: 7.63 person-days  
**Deliverables**: `OrgDocument/orgModel/01`; `OrgDocument/orgModel/03`; `OrgDocument/orgModel/org-model-map.html`; `artifacts/Analysis/disposition-decisions.md`; `artifacts/Documentation/change-summary.md`; `artifacts/Testing/compliance-report.md`; `artifacts/Testing/hierarchy-validation-report.md`

## Milestones

| Milestone | Target | Depends On | Status |
|---|---|---|---|
| M1 Metadata and scripts ready | Working day 10.93 | T01, T02, T03 | Reached 2026-12-15 |
| M2 Skills and checks ready | Working day 17.82 | T04, T05, T06, T07, T08, T09, T10 | Reached 2026-12-15 |
| M3 Acceptance before remediation | Working day 18.95 | T11 | Reached 2026-12-15 |
| M4 Owner decisions recorded | Working day 20.62 | T12 | Reached 2026-12-15 |
| M5 orgModel remediated and rechecked | Working day 25.75 | T13, T14 | Reached 2026-12-15 |
| M6 Owner sign-off | Working day 26.58 | T15 | Reached 2026-12-15 |

## Schedule and Capacity

- **Total expected effort**: 26.58 person-days (80% interval 23.68–29.48; 95% 22.15–31.01).
- **Contingency**: 2.9-day project buffer, sized at 1.28 × project standard deviation × 1.5.
- **Staffing**: one person at 100%, assumed and not confirmed; the owner decides at T12 and signs off at T15.
- **Start date**: uncommitted. Targets are working days from the start.
- **Critical path**: T01 → T02 → T07 → T09 → T11 → T12 → T13 → T14 → T15, 17.56 days with unlimited people; with one person the whole 26.58 days is one chain.
- **Calibration**: PRJ-10's tasks finished in two calendar days against a 29.82 person-day estimate; elapsed time here may likewise be much shorter (see estimation-confidence.md).

## Risk Management

- **Remediation size (T13)**: each control the owner chooses to decompose now adds about a child model of work. *Mitigation*: T12 agrees what is decomposed in this project; the rest stays planned.
- **Shared classes in model 01**: ownership is an open question. *Mitigation*: T05 sets the rule; T12 records the owner's choices.
- **Gate strictness (T09)**: the new S10 check can block older processes. *Mitigation*: relaxed archetypes treat HC-1 as soft; the backfill gives a quick path.
- **Parser drift (T07)**: two parsers of the same diagrams disagree. *Mitigation*: reuse build_metadata.py's parser.
- **Source status**: SKILL-REQ-001 is still marked Draft. *Mitigation*: confirm with the owner before the skill changes are released.

## Changelog

- 2026-12-14: Plan written from the task breakdown, effort estimates and schedule; project status left at Initialized.
- 2026-12-14: Owner marked the project In Progress and started T01. The schedule is not re-dated: staffing and working calendar are still unconfirmed, so targets stay in working days from 2026-12-14.
- 2026-12-15: All 15 tasks completed and M1–M6 reached; the owner signed off on the change summary (T15). Owner: "Yes, mark PRJ-11 Complete". Status In Progress → Complete, ahead of the planned 26.58 working days.
