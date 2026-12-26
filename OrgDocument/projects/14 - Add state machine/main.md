<!-- Identifier: PRJ-14 -->

# 14 - Add state machine

## Overview
Add state machines to the EDPS skill system: each business entity in the orgModel gets a lifecycle (its states and the transitions between them, for example a project record going from draft to active to closed), kept beside the domain model that defines the entity, and built and checked by the skills. Today the orgModel describes entities by their properties and relationships ([domain models](../../orgModel/domain-model.md)) and the messages that read or change them ([collaboration diagrams](../../orgModel/hierarchy-index.md)), but not by the states they move through.

**Archetype**: flat  
**Collaboration Mode**: Solo  
**Status**: Development — M2 Reached  
**Created**: 2026-12-25  
**Branch**: `iteration-9` (started from `main` at `119cb01`)  

## Structure
- [`artifacts/main.md`](artifacts/main.md) — Index of supporting materials and analysis outputs
- [`tasks/main.md`](tasks/main.md) — Index of individual task files and tracking documents

## Key Documents
- [`project-plan.md`](project-plan.md) — Project planning and timeline
- [`README.md`](README.md) — Project summary and quick reference
- [`tasks/README.md`](tasks/README.md) — Task overview and tracking
- [`artifacts/Analysis/goals.md`](artifacts/Analysis/goals.md) — Goals SC-001 to SC-006
- [`artifacts/Analysis/task-breakdown.md`](artifacts/Analysis/task-breakdown.md) — Tasks T01-T12 in five phases
- [`artifacts/Analysis/requirements.md`](artifacts/Analysis/requirements.md) — Requirements R-001 to R-021; open questions OQ-1 to OQ-4 answered
- [`artifacts/Source Materials/main.md`](artifacts/Source%20Materials/main.md) — Original project documents, notes and references

## Dependencies
- The skills that write and read the domain models: `edps-documentation-automation`, `edps-orgmodel-update`, `edps-hierarchy-management`, `edps-domain-extractconcepts`, `edps-model-validatealignment`
- The process models in [`OrgDocument/orgModel`](../../orgModel/hierarchy-index.md) (01, 02, 03) and their domain models

## Success Criteria
SC-001 to SC-006 in [goals.md](artifacts/Analysis/goals.md): every entity that changes has a lifecycle at its class home, or is recorded as needing none; the check reports structure and message mismatches as warnings; the skill proposes the list and drafts; existing skills keep lifecycles; the skill is generic, gated and tested; the owner confirms the lifecycles are useful.

## Timeline
16.07 person-days on the conventional estimates (one person, calendar uncommitted); about 5–10 hours of work at the recorded pace of PRJ-12 and PRJ-13. Milestones M1–M5 in the [milestone plan](artifacts/Analysis/milestone-plan.md); [schedule](artifacts/Analysis/project-schedule.md).

---
**Project Status**: Development — M2 Reached  
**Last Updated**: 2026-12-25  
**Next Steps**: T06 — existing skills keep lifecycles; T07 — the gate; T08 — the owner confirms which of the 11 entities need a lifecycle
