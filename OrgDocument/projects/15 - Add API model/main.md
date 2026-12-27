<!-- Identifier: PRJ-15 -->

# 15 - Add API model

## Overview
Model the interface of a software boundary that other systems use. A boundary used by people gets a UI model (its screens); a boundary used only by other systems today gets an empty UI model, and its interface is spread over the collaboration diagram's messages, the use-case scripts and the domain classes, with no contract and no check that they agree. This project adds an **API model**: the operations such a boundary offers, each with its use case, the entities it reads and changes, its data and errors, built and checked by the skills.

**Archetype**: flat  
**Collaboration Mode**: Solo  
**Status**: Complete — owner signed off 2026-12-27  
**Created**: 2026-12-26  
**Branch**: `iteration-10` (started from `main` at `d100bd0`)  

## Structure
- [`artifacts/main.md`](artifacts/main.md) — Index of supporting materials and analysis outputs
- [`tasks/main.md`](tasks/main.md) — Index of individual task files and tracking documents

## Key Documents
- [`project-plan.md`](project-plan.md) — Project planning and timeline
- [`README.md`](README.md) — Project summary and quick reference
- [`tasks/README.md`](tasks/README.md) — Task overview and tracking
- [`artifacts/Design/api-model-design.md`](artifacts/Design/api-model-design.md) — The approved API model design (T01)
- [`artifacts/Analysis/goals.md`](artifacts/Analysis/goals.md) — Goals SC-001 to SC-006
- [`artifacts/Analysis/task-breakdown.md`](artifacts/Analysis/task-breakdown.md) — Tasks T01-T12 in five phases
- [`artifacts/Analysis/requirements.md`](artifacts/Analysis/requirements.md) — Requirements R-001 to R-020; open questions OQ-1 to OQ-5 answered
- [`artifacts/Documentation/change-summary.md`](artifacts/Documentation/change-summary.md) — What the project changed, for the owner's sign-off
- [`artifacts/Source Materials/main.md`](artifacts/Source%20Materials/main.md) — Original project documents, notes and references

## Dependencies
- The boundary modelling skills: `edps-usecase-generatemodel`, `edps-ui-generatemodel`, `edps-model-validatealignment`, `edps-diagram-generatecollaboration`, `edps-hierarchy-management` (boundary type)
- The process models in [`OrgDocument/orgModel`](../../orgModel/hierarchy-index.md), whose boundaries are all software and none of which offers an API today

## Success Criteria
SC-001 to SC-006 in [goals.md](artifacts/Analysis/goals.md): software boundaries used by other systems have an API model of their operations; which boundaries need one follows from their actors; the alignment round checks it against the messages, use cases and entities; a new generic skill produces it; it is proved on the worked example with this orgModel unchanged; the owner confirms it is useful.

## Timeline
15.48 person-days on the conventional estimates (one person, calendar uncommitted); about 4–8 hours of work at the recorded pace of PRJ-12 to PRJ-14. Milestones M1–M5 in the [milestone plan](artifacts/Analysis/milestone-plan.md); [schedule](artifacts/Analysis/project-schedule.md).

---
**Project Status**: Complete — owner signed off 2026-12-27  
**Last Updated**: 2026-12-27  
**Next Steps**: none; merge `iteration-10` to main when the owner chooses ([change summary](artifacts/Documentation/change-summary.md))
