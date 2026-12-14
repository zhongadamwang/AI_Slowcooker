<!-- Identifier: PRJ-08 -->

# 08 - Building Network diagram graph

## Overview
Build standalone software that creates and displays network diagram graphs (nodes and the links between them).

**Archetype**: standard  
**Collaboration Mode**: Solo  
**Status**: In Progress — resumed 2026-12-14 after [PRJ-10](../10%20-%20Building%20Skills%20Iteration%207/main.md) improved the orgModel (13 of 16 tasks done, M1–M5 reached)  
**Created**: 2026-12-09  

## Structure
- [`artifacts/main.md`](artifacts/main.md) — Index of supporting materials and analysis outputs
- [`tasks/main.md`](tasks/main.md) — Index of individual task files and tracking documents

## Key Documents
- [`project-plan.md`](project-plan.md) — Detailed project planning and timeline
- [`README.md`](README.md) — Project summary and quick reference
- [`tasks/README.md`](tasks/README.md) — Task overview and tracking
- [`artifacts/Source Materials/main.md`](artifacts/Source%20Materials/main.md) — Original project documents, references, and drafts
- [`../../orgModel/03/main.md`](../../orgModel/03/main.md) — Linked organizational process model (03 - Org Model Maintenance and Viewing; named Network Diagram Graph Process until PRJ-10, 2026-12-13)

## Current Work

**Resumed** 2026-12-14 after [PRJ-10](../10%20-%20Building%20Skills%20Iteration%207/main.md) improved the orgModel (on hold 2026-12-13 to 2026-12-14). The map was re-checked on the improved models: 15 models on 4 levels, 50 entities all with a class, 0 warnings ([validation report](artifacts/Testing/validation-report.md#re-check-on-the-improved-orgmodel-2026-12-14)). T14, T15 and T16 stay in progress, each waiting on the two owner checks below.

**Paused** 2026-12-11 to 2026-12-12 while PRJ-09 renamed model folders to number-only (model names now come from the hierarchy index, DD-013).

**Where it stands**: T01–T13 done; M1–M5 reached. The map page works end to end on the real orgModel: model tree, level overviews, focused model with named rings (DD-011), entity cards, and selectable lines that highlight the boxes they cross. Remaining: T14, T15, T16 (M6 Release). See [task-tracking.md](tasks/task-tracking.md).

**Completed 2026-12-13: [T13 - Polish the game-like feel and ease of use](tasks/T13-polish-the-game-like-feel-and-ease-of-use.md)**. The owner walked through the page and signed off R-017 to R-019 for the current modeling specifications (DD-009). Built:
- Ghost chips for relationships with one end off the map (I-7), placed clear of boxes, entities, rings and each other
- Submodel names kept inside their box
- Class names, property types and relationship labels shown in words (DD-014)

No legend: the owner kept the T08 design (2026-12-12).

**In progress: [T14 - Make map updates routine](tasks/T14-make-map-updates-routine.md)** (started 2026-12-13). One command now refreshes the hierarchy metadata and rebuilds the page (`--refresh`); it is shown end to end by a test that adds an entity. Open: the owner runs it once at M6 (DD-009).

**Also in progress: [T16 - Write user and maintainer guide](tasks/T16-write-user-and-maintainer-guide.md)**: [org-model-map-guide.md](artifacts/Documentation/org-model-map-guide.md) written; its maintainer steps work in a fresh copy. Open: the owner's review.

**In progress: [T15 - End-to-end validation](tasks/T15-end-to-end-validation.md)**: [validation report](artifacts/Testing/validation-report.md) drafted. SC-001 to SC-007 pass, SC-008 open, no failures.

**Code** (in the [`org-model-map`](../../../.github/skills/org-model-map/SKILL.md) skill):
- `scripts/build_map_data.py` builds the map data; `scripts/build_map_page.py` writes the single-file page
- `assets/map-scene.js` (layout and card logic, no DOM) and `assets/map-page.js` (SVG rendering and interaction)
- Tests: `scripts/test_build_map_data.py` and `scripts/test_map_page.py` (scene tests need Node.js)

**Rebuild the pages**:
- Real orgModel: `python3 .github/skills/org-model-map/scripts/build_map_page.py --refresh --out OrgDocument/orgModel/org-model-map.html` (the [saved map](../../orgModel/org-model-map.html); the copy in `artifacts/Testing` is dated test evidence)
- Test outputs below go to [artifacts/Testing](artifacts/Testing/main.md)
- Sample data: add `--data "OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/sample-map-data.json"` and write `org-model-map-sample.html`
- Test models: `--refresh --orgmodel "OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel"` and write `org-model-map-test.html`

**Design to follow**: [map-design.md](artifacts/Documentation/map-design.md) (approved at M3), the [approved mockup](artifacts/Documentation/mockup/org-model-map-mockup.html), and [design-decisions.md](artifacts/Analysis/design-decisions.md) DD-001 to DD-014.

**Schedule**: not re-run on resuming. The pauses were short and the remaining work is two owner checks, so the forecast (2027-02-09, 2027-02-15 with buffer) stands.

## Dependencies
- Schema 1.3 of `hierarchy-metadata.json` and a build/refresh step in `hierarchy-management` (T02–T05)
- orgModel processes with collaboration and domain-model diagrams

## Success Criteria
See [goals.md](artifacts/Analysis/goals.md) — 8 success criteria (SC-001 to SC-008); no measurable targets yet

## Timeline
See [project-plan.md](project-plan.md): started 2026-12-10; planned finish 2027-02-15 including buffer (one person, holidays not deducted)

---
**Project Status**: In Progress — T14, T15 and T16 wait on two owner checks (13 of 16 tasks done, M1–M5 reached)  
**Last Updated**: 2026-12-13  
**Next Steps**: owner runs the update step once (T14) and reviews the guide (T16); record both in the validation report (T15), then M6
