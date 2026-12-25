# Project Plan — 12 - Building Process Navigator

**Project ID**: PRJ-12  
**Archetype**: flat  
**Start Date**: 2026-12-16  
**Target Completion**: TBD (calendar uncommitted; 34.88 + 3.98 working days on PERT, 4–7 calendar days at the recorded pace)  
**Status**: Phase 0 complete; navigator planned, estimated and scheduled; T12 to T25 complete; milestones M1 to M4 reached, the navigator gate passed and the owner accepted the walkthrough 2026-12-24; T26 (docs and close-out) next  

## Executive Summary
Build the process navigator: one self-contained HTML page that plays each orgModel process level as a game-style scene, with figures for the participants passing inputs and deliverables, step by step or animated, for stakeholders who do not read sequence diagrams. It covers every process and the organization's domain model, opens a model's flow, domain model and sub-processes, and links both ways with the org model map. Built as the skill `edps-process-navigator`. See [requirements](artifacts/Analysis/requirements.md), [goals](artifacts/Analysis/goals.md) and the [task breakdown](artifacts/Analysis/task-breakdown.md).

## Project Phases

### Phase 0: Entity Placement Fixes
**Duration**: about 9-12 days  
**Deliverables**: The open points of the [entity placement feedback](artifacts/Source%20Materials/EDPS%20skills%20feedback%20entity%20placement.md) fixed in the skills, orgModel 02 and 03 reviewed for master data, owner sign-off (tasks T01-T11; [change record](artifacts/Changes/CHG-001-entity-placement.md))  
**Rule**: the skills are fixed before any navigator feature is built, and skill files never reference this project

| Order | Tasks | Focus |
|---|---|---|
| 1 | T01, T02, T03, T04, T05 | Skills that write models stop producing copied classes |
| 2 | T06, T07 | Skills that read models: the map and the alignment validator |
| 3 | T08, T09, T10 | Models 02 and 03, test independence, small fixes |
| 4 | T11 | Close-out and sign-off |

Decisions (confirmed by the owner on 2026-12-23):

| ID | Question | Decision |
|---|---|---|
| D1 | HE-3 kept its ID with a new meaning; use new IDs instead? | Keep HE-3; the edps-compliance 1.3.0 note records the change |
| D3 | How does a reference name a class in another model? | `<model folder>:<Class>`, for example `05/02:UIModelEntry` |
| D4 | Carry-down exclusions | Not written from schema 1.5; 1.4 files that have them still validate |

### Phase 1: Scene Data
**Effort**: 6.1 person-days (PERT)  
**Tasks**: T12, T13, T14  
**Focus**: Read every process into scenes: participants, messages, levels, roles and the items passed.

### Phase 2: Look and Feel
**Effort**: 5.7 person-days (PERT)  
**Tasks**: T15, T16  
**Focus**: Settle the scene design with the owner and draw the figure and icon set.

### Phase 3: The Page
**Effort**: 17.3 person-days (PERT)  
**Tasks**: T17, T18, T19, T20, T21, T22, T23  
**Focus**: Build the single-page navigator: stage, step-through, animation, levels, model access and map links.

### Phase 4: Verify and Release
**Effort**: 5.8 person-days (PERT)  
**Tasks**: T24, T25, T26  
**Focus**: Test, walk through with the owner, document and sign off.

## Risk Management
- Overlap with the org model map (PRJ-08): settled by R-017 (the map is the overview, the navigator the story, linked both ways); T23 changes the map additively and keeps its tests passing
- How alt/else, opt and loop blocks are played: decided with the owner in T15
- Game style versus legibility for a presenting audience: checked on the mock (T15) and in the walkthrough (T25)
