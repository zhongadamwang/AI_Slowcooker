<!-- Identifier: PRJ-12 -->

# 12 - Building Process Navigator

## Overview
Build software for exploring the organization's process models (orgModel 01, 02 and 03) level by level: each process's flow, collaborations, sub-processes and domain model, with links between them. It complements the [org model map](../../orgModel/org-model-map.html) built in [PRJ-08](../08%20-%20Building%20Network%20diagram%20graph/main.md). Requirements: [requirements.md](artifacts/Analysis/requirements.md).

**Archetype**: flat  
**Collaboration Mode**: Solo  
**Status**: Initialized — Requirements Ingested  
**Created**: 2026-12-16  
**Branch**: `process-navigator` (started from `fix-decomposition-allocation`)  

## Structure
- [`artifacts/main.md`](artifacts/main.md) — Index of supporting materials and analysis outputs
- [`tasks/main.md`](tasks/main.md) — Index of individual task files and tracking documents

## Key Documents
- [`project-plan.md`](project-plan.md) — Project planning and timeline
- [`README.md`](README.md) — Project summary and quick reference
- [`tasks/README.md`](tasks/README.md) — Task overview and tracking
- [`artifacts/Source Materials/main.md`](artifacts/Source%20Materials/main.md) — Original project documents, notes and references

## Dependencies
- Reads the process models in [`OrgDocument/orgModel`](../../orgModel/hierarchy-index.md) (01, 02, 03) and their hierarchy metadata (schema 1.4 from [PRJ-11](../11%20-%20Building%20Skills%20Iteration%208/main.md))
- This branch includes the unmerged work of `fix-model-hierarchy-naming` (PR #6) and `fix-decomposition-allocation` (PRJ-11)

## Success Criteria
To be defined from the requirements.

## Timeline
To be defined in [project-plan.md](project-plan.md).

---
**Project Status**: Initialized — Requirements Ingested  
**Last Updated**: 2026-12-16  
**Next Steps**: [14 requirements](artifacts/Analysis/requirements.md) ingested from the [owner's description](artifacts/Source%20Materials/process-navigator-description.md), with 7 open questions; next, answer the open questions, then extract goals and plan the work
