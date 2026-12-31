<!-- Identifier: PRJ-16 -->

# 16 - Extract rules

## Overview
Business rules and constraints are recognised by the analysis skills but stay in project files; in the orgModel they are hand-written `## Business Rules` lists in the domain models, with no IDs, no source references and no checks, and the orgModel's references to sources do not carry what they refer to. This project gives rules a home in the orgModel: `rules.md` and `rules.json` in each model folder, each rule with an ID, a plain statement, a kind, what it applies to and a trace-only source reference; a skill that extracts them; references from use-case scripts and API errors, checked in the alignment round; and a context rule that agents work from the orgModel and open sources only when tracing is allowed.

**Archetype**: flat  
**Collaboration Mode**: Solo  
**Status**: Complete — owner signed off 2026-12-31  
**Created**: 2026-12-30  
**Branch**: `extract-rules` (started from `main` at `a66aec8`)  

## Structure
- [`artifacts/main.md`](artifacts/main.md) — Index of supporting materials and analysis outputs
- [`tasks/main.md`](tasks/main.md) — Index of individual task files and tracking documents

## Key Documents
- [`project-plan.md`](project-plan.md) — Project planning and timeline
- [`README.md`](README.md) — Project summary and quick reference
- [`tasks/README.md`](tasks/README.md) — Task overview and tracking
- [`artifacts/Analysis/goals.md`](artifacts/Analysis/goals.md) — Goals SC-001 to SC-006
- [`artifacts/Analysis/task-breakdown.md`](artifacts/Analysis/task-breakdown.md) — Tasks T01-T14 in five phases
- [`artifacts/Analysis/requirements.md`](artifacts/Analysis/requirements.md) — Requirements R-001 to R-024; open questions OQ-1 to OQ-7 answered
- [`artifacts/Source Materials/main.md`](artifacts/Source%20Materials/main.md) — Original project documents, notes and references

## Dependencies
- The analysis skills that classify rules: `edps-requirements-sanitize`, `edps-requirements-ingest`, `edps-goals-extract`, `edps-process-w5h`, `edps-domain-extractconcepts`
- The modelling skills that will cite or check rules: `edps-orgmodel-update`, `edps-usecase-generatemodel`, `edps-api-generatemodel`, `edps-entity-lifecycle`, `edps-model-validatealignment`, `edps-hierarchy-management`
- The process models in [`OrgDocument/orgModel`](../../orgModel/hierarchy-index.md), whose 14 `## Business Rules` sections are migrated

## Success Criteria
SC-001 to SC-006 in [goals.md](artifacts/Analysis/goals.md): each model's rules and constraints are in rules.md/rules.json with ID, statement, kind, target and source; a new generic skill extracts them and edps-orgmodel-update applies them; use-case scripts and API errors cite them, checked in the alignment round; source references are trace-only and a context rule is stated; the 14 existing sections are migrated; the owner confirms an agent can work from the orgModel alone.

## Timeline
20.14 person-days on the conventional estimates (one person, calendar uncommitted); about 3–9 hours of work at the recorded pace of PRJ-12 to PRJ-15. Milestones M1–M5 in the [milestone plan](artifacts/Analysis/milestone-plan.md); [schedule](artifacts/Analysis/project-schedule.md).

---
**Project Status**: Complete — owner signed off 2026-12-31  
**Last Updated**: 2026-12-30  
**Next Steps**: The owner reviews the estimates and schedule; then T01 — design the rules format and its checks, for the owner's approval
