<!-- Identifier: PRJ-08 -->

# 08 - Building Network diagram graph

## Overview
Build standalone software that creates and displays network diagram graphs (nodes and the links between them).

**Archetype**: standard  
**Collaboration Mode**: Solo  
**Status**: In Progress — T13 in progress (12 of 16 tasks done, M1–M5 reached; resumed 2026-12-12 after a one-day pause)  
**Created**: 2026-12-09  

## Structure
- [`artifacts/main.md`](artifacts/main.md) — Index of supporting materials and analysis outputs
- [`tasks/main.md`](tasks/main.md) — Index of individual task files and tracking documents

## Key Documents
- [`project-plan.md`](project-plan.md) — Detailed project planning and timeline
- [`README.md`](README.md) — Project summary and quick reference
- [`tasks/README.md`](tasks/README.md) — Task overview and tracking
- [`artifacts/Source Materials/main.md`](artifacts/Source%20Materials/main.md) — Original project documents, references, and drafts
- [`../../orgModel/03/main.md`](../../orgModel/03/main.md) — Linked organizational process model (03 - Network Diagram Graph Process)

## Current Work (resumed 2026-12-12)

**Paused** 2026-12-11 to 2026-12-12 while PRJ-09 renamed model folders to number-only (model names now come from the hierarchy index, DD-013).

**Where it stands**: T01–T12 done; M1–M5 reached. The map page works end to end on the real orgModel: model tree, level overviews, focused model with named rings (DD-011), entity cards, and selectable lines that highlight the boxes they cross. Remaining: T13 → T14 → T15 → T16 (M6 Release). See [task-tracking.md](tasks/task-tracking.md).

**Current task: [T13 - Polish the game-like feel and ease of use](tasks/T13-polish-the-game-like-feel-and-ease-of-use.md)**, ending with the owner's walkthrough of R-017 to R-019 on the finished page (DD-009). Done on 2026-12-12:
- Ghost chips for relationships with one end off the map (I-7), placed clear of boxes, entities, rings and each other
- Submodel names kept inside their box
- Class names, property types and relationship labels shown in words (DD-014)

No legend: the owner kept the T08 design (2026-12-12). Open: the owner's walkthrough of R-017 to R-019.

**Code** (in the [`org-model-map`](../../../.github/skills/org-model-map/SKILL.md) skill):
- `scripts/build_map_data.py` builds the map data; `scripts/build_map_page.py` writes the single-file page
- `assets/map-scene.js` (layout and card logic, no DOM) and `assets/map-page.js` (SVG rendering and interaction)
- Tests: `scripts/test_build_map_data.py` and `scripts/test_map_page.py` (scene tests need Node.js)

**Rebuild the pages** (outputs in [artifacts/Testing](artifacts/Testing/main.md)):
- Real orgModel: `python3 .github/skills/org-model-map/scripts/build_map_page.py --out "OrgDocument/projects/08 - Building Network diagram graph/artifacts/Testing/org-model-map.html"`
- Sample data: add `--data "OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/sample-map-data.json"` and write `org-model-map-sample.html`
- Test models: `--orgmodel "OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel"` and write `org-model-map-test.html`

**Design to follow**: [map-design.md](artifacts/Documentation/map-design.md) (approved at M3), the [approved mockup](artifacts/Documentation/mockup/org-model-map-mockup.html), and [design-decisions.md](artifacts/Analysis/design-decisions.md) DD-001 to DD-014.

**Schedule**: the plan's dates assume no pause. If the pause is long, re-run `plan-buildschedule` and refresh the plan before resuming.

## Dependencies
- Schema 1.3 of `hierarchy-metadata.json` and a build/refresh step in `hierarchy-management` (T02–T05)
- orgModel processes with collaboration and domain-model diagrams

## Success Criteria
See [goals.md](artifacts/Analysis/goals.md) — 8 success criteria (SC-001 to SC-008); no measurable targets yet

## Timeline
See [project-plan.md](project-plan.md): started 2026-12-10; planned finish 2027-02-15 including buffer (one person, holidays not deducted)

---
**Project Status**: In Progress — T13 in progress (12 of 16 tasks done, M1–M5 reached)  
**Last Updated**: 2026-12-12  
**Next Steps**: T13 (game-like look and simplicity), then T14–T16 towards M6
