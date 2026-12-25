<!-- Identifier: PRJ-13 -->

# 13 - Split map and navigator to depth

## Overview
Build the [org model map](../../orgModel/org-model-map.html) and the [process navigator](../../orgModel/process-navigator.html) in each model folder, each covering only that level's models and processes, instead of one pair of pages at the orgModel root. A change in a deeper model then rebuilds only the pages of the levels it touches, saving time and computing. Each level's pages link to their parent's and children's, so browsing stays smooth and can start at any level. Both pages were built in [PRJ-08](../08%20-%20Building%20Network%20diagram%20graph/main.md) and [PRJ-12](../12%20-%20Building%20Process%20Navigator/main.md).

**Archetype**: flat  
**Collaboration Mode**: Solo  
**Status**: Initialized — Awaiting Requirements Analysis  
**Created**: 2026-12-25  
**Branch**: `split-map-navigator` (started from `main` at `32eacff`)  

## Structure
- [`artifacts/main.md`](artifacts/main.md) — Index of supporting materials and analysis outputs
- [`tasks/main.md`](tasks/main.md) — Index of individual task files and tracking documents

## Key Documents
- [`project-plan.md`](project-plan.md) — Project planning and timeline
- [`README.md`](README.md) — Project summary and quick reference
- [`tasks/README.md`](tasks/README.md) — Task overview and tracking
- [`artifacts/Source Materials/main.md`](artifacts/Source%20Materials/main.md) — Original project documents, notes and references

## Dependencies
- Skills `edps-org-model-map` (2.8.0) and `edps-process-navigator` (1.0.0), and `edps-orgmodel-update` (1.4.0), which rebuilds both pages
- The process models in [`OrgDocument/orgModel`](../../orgModel/hierarchy-index.md) (01, 02, 03) and their hierarchy metadata

## Success Criteria
To be defined from the requirements.

## Timeline
To be defined in [project-plan.md](project-plan.md).

---
**Project Status**: Initialized — Awaiting Requirements Analysis  
**Last Updated**: 2026-12-25  
**Next Steps**: Analyse the owner's description into requirements, settle the open questions, then plan the work
