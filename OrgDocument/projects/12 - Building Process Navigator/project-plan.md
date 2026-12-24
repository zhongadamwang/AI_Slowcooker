# Project Plan — 12 - Building Process Navigator

**Project ID**: PRJ-12  
**Archetype**: flat  
**Start Date**: 2026-12-16  
**Target Completion**: TBD  
**Status**: Phase 0 complete (signed off 2026-12-24); navigator requirements next  

## Executive Summary
Build software for exploring the orgModel processes level by level: flow, collaborations, sub-processes and domain model, with links between them. To be refined once the requirements are described.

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

### Phase 1: Requirements Analysis and Planning
**Duration**: TBD  
**Deliverables**: Requirements, goals, task breakdown

### Phase 2: Build
**Deliverables**: TBD

### Phase 3: Integration and Testing
**Deliverables**: Testing against orgModel 01, 02 and 03, documentation updates

## Risk Management
- Overlap with the org model map (PRJ-08): the boundary between the two is to be decided in the requirements
