<!-- Identifier: PRJ-14 -->

# 14 - Add state machine

## Overview
Add state machines to the EDPS skill system: each business entity in the orgModel gets a lifecycle (its states and the transitions between them, for example a project record going from draft to active to closed), kept beside the domain model that defines the entity, and built and checked by the skills. Today the orgModel describes entities by their properties and relationships ([domain models](../../orgModel/domain-model.md)) and the messages that read or change them ([collaboration diagrams](../../orgModel/hierarchy-index.md)), but not by the states they move through.

**Archetype**: flat  
**Collaboration Mode**: Solo  
**Status**: Analysis — Requirements Done  
**Created**: 2026-12-25  
**Branch**: `iteration-9` (started from `main` at `119cb01`)  

## Structure
- [`artifacts/main.md`](artifacts/main.md) — Index of supporting materials and analysis outputs
- [`tasks/main.md`](tasks/main.md) — Index of individual task files and tracking documents

## Key Documents
- [`project-plan.md`](project-plan.md) — Project planning and timeline
- [`README.md`](README.md) — Project summary and quick reference
- [`tasks/README.md`](tasks/README.md) — Task overview and tracking
- [`artifacts/Analysis/requirements.md`](artifacts/Analysis/requirements.md) — Requirements R-001 to R-021; open questions OQ-1 to OQ-4 answered
- [`artifacts/Source Materials/main.md`](artifacts/Source%20Materials/main.md) — Original project documents, notes and references

## Dependencies
- The skills that write and read the domain models: `edps-documentation-automation`, `edps-orgmodel-update`, `edps-hierarchy-management`, `edps-domain-extractconcepts`, `edps-model-validatealignment`
- The process models in [`OrgDocument/orgModel`](../../orgModel/hierarchy-index.md) (01, 02, 03) and their domain models

## Success Criteria
To be defined from the requirements.

## Timeline
To be defined in [project-plan.md](project-plan.md).

---
**Project Status**: Analysis — Requirements Done  
**Last Updated**: 2026-12-25  
**Next Steps**: Goals and task breakdown, then estimates and schedule
