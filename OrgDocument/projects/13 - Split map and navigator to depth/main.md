<!-- Identifier: PRJ-13 -->

# 13 - Split map and navigator to depth

## Overview
Build the [org model map](../../Model%20navigation/org-model-map.html) and the [process navigator](../../Model%20navigation/process-navigator.html) for each model level, each covering only that level's models and processes, instead of one pair of pages at the orgModel root. The pages go in a separate folder, `OrgDocument/Model navigation`, whose folders mirror the model hierarchy, so building them never touches the model data. A change in a deeper model then rebuilds only the pages of the levels it touches, saving time and computing. Each level's pages link to their parent's and children's, so browsing stays smooth and can start at any level. Both pages were built in [PRJ-08](../08%20-%20Building%20Network%20diagram%20graph/main.md) and [PRJ-12](../12%20-%20Building%20Process%20Navigator/main.md).

**Archetype**: flat  
**Collaboration Mode**: Solo  
**Status**: Complete — M5 Reached, signed off 2026-12-25  
**Created**: 2026-12-25  
**Branch**: `split-map-navigator` (started from `main` at `32eacff`)  

## Structure
- [`artifacts/main.md`](artifacts/main.md) — Index of supporting materials and analysis outputs
- [`tasks/main.md`](tasks/main.md) — Index of individual task files and tracking documents

## Key Documents
- [`project-plan.md`](project-plan.md) — Project planning and timeline
- [`README.md`](README.md) — Project summary and quick reference
- [`tasks/README.md`](tasks/README.md) — Task overview and tracking
- [`artifacts/Analysis/goals.md`](artifacts/Analysis/goals.md) — Goals SC-001 to SC-007
- [`artifacts/Analysis/task-breakdown.md`](artifacts/Analysis/task-breakdown.md) — Tasks T01-T15 in five phases
- [`artifacts/Source Materials/main.md`](artifacts/Source%20Materials/main.md) — Original project documents, notes and references
- [`artifacts/Documentation/change-summary.md`](artifacts/Documentation/change-summary.md) — What the project built, for the owner's sign-off
- [`artifacts/Analysis/requirements.md`](artifacts/Analysis/requirements.md) — Requirements R-001 to R-036; open questions OQ-1 to OQ-8 answered

## Dependencies
- Skills `edps-org-model-map` (2.8.0) and `edps-process-navigator` (1.0.0), and `edps-orgmodel-update` (1.4.0), which rebuilds both pages
- The process models in [`OrgDocument/orgModel`](../../orgModel/hierarchy-index.md) (01, 02, 03) and their hierarchy metadata

## Success Criteria
SC-001 to SC-007 in [goals.md](artifacts/Analysis/goals.md): per-level pages in a mirrored Model navigation folder; links up, down and across; step inside and back; only changed pages rebuilt, measured; nothing written into the orgModel; cross-level entities link to their home; a smooth walkthrough with the owner.

## Timeline
27.71 person-days on the conventional estimates (one person, calendar uncommitted); about 8–17 hours of work at PRJ-12's recorded pace. Milestones M1–M5 in the [milestone plan](artifacts/Analysis/milestone-plan.md); [schedule](artifacts/Analysis/project-schedule.md).

---
**Project Status**: Complete — M5 Reached, signed off 2026-12-25  
**Last Updated**: 2026-12-25  
**Next Steps**: none; the [change summary](artifacts/Documentation/change-summary.md) records what was built
