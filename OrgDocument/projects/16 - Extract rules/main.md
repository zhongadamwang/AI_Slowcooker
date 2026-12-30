<!-- Identifier: PRJ-16 -->

# 16 - Extract rules

## Overview
Business rules and constraints are recognised by the analysis skills but stay in project files; in the orgModel they are hand-written `## Business Rules` lists in the domain models, with no IDs, no source references and no checks, and the orgModel's references to sources do not carry what they refer to. This project gives rules a home in the orgModel: `rules.md` and `rules.json` in each model folder, each rule with an ID, a plain statement, a kind, what it applies to and a trace-only source reference; a skill that extracts them; references from use-case scripts and API errors, checked in the alignment round; and a context rule that agents work from the orgModel and open sources only when tracing is allowed.

**Archetype**: flat  
**Collaboration Mode**: Solo  
**Status**: Initialized — Requirements Approved  
**Created**: 2026-12-30  
**Branch**: `extract-rules` (started from `main` at `a66aec8`)  

## Structure
- [`artifacts/main.md`](artifacts/main.md) — Index of supporting materials and analysis outputs
- [`tasks/main.md`](tasks/main.md) — Index of individual task files and tracking documents

## Key Documents
- [`project-plan.md`](project-plan.md) — Project planning and timeline
- [`README.md`](README.md) — Project summary and quick reference
- [`tasks/README.md`](tasks/README.md) — Task overview and tracking
- [`artifacts/Analysis/requirements.md`](artifacts/Analysis/requirements.md) — Requirements R-001 to R-024; open questions OQ-1 to OQ-7 answered
- [`artifacts/Source Materials/main.md`](artifacts/Source%20Materials/main.md) — Original project documents, notes and references

## Dependencies
- The analysis skills that classify rules: `edps-requirements-sanitize`, `edps-requirements-ingest`, `edps-goals-extract`, `edps-process-w5h`, `edps-domain-extractconcepts`
- The modelling skills that will cite or check rules: `edps-orgmodel-update`, `edps-usecase-generatemodel`, `edps-api-generatemodel`, `edps-entity-lifecycle`, `edps-model-validatealignment`, `edps-hierarchy-management`
- The process models in [`OrgDocument/orgModel`](../../orgModel/hierarchy-index.md), whose 14 `## Business Rules` sections are migrated

## Success Criteria
To be defined from the requirements.

## Timeline
To be defined in [project-plan.md](project-plan.md).

---
**Project Status**: Initialized — Requirements Approved  
**Last Updated**: 2026-12-30  
**Next Steps**: Goals and task breakdown for the owner's review
