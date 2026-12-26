# T14 - Walk through the per-level pages with the owner

**Task ID**: T14  
**Phase**: Phase 5 - Verify and Release  
**Priority**: P1-High  
**Estimated Effort**: 1.25 person-days (PERT; calibrated 0.4–0.8 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

The owner opens pages at several levels, moves up, down and across, and steps inside and back.

## Objectives

- Confirm navigation is smooth

## Detailed Requirements

Covers R-012, R-013, R-014, R-015 (goals SC-002, SC-007).

- **FR-14.1**: Walkthrough from a deep level and from the root
- **FR-14.2**: Feedback recorded; small fixes made, larger ones become tasks

## Acceptance Criteria

- [x] The owner confirms moving between levels feels smooth ("All things I tried are good")
- [x] R-015 confirmed: "All links are correct" (2026-12-25)
- [x] The owner accepts the map as revised after the walkthrough: "The revised map is working as expected" (2026-12-25)

## Walkthrough (2026-12-25)

**Round 1.** The owner tried the walkthrough steps (moving around the map, the cross-level entity card, stepping inside and back in the navigator, switching between a level's map and navigator, starting at the organization level) and found them all good. Three points about the map ([feedback, verbatim](../artifacts/Source%20Materials/walkthrough-feedback.md)), which became R-034 to R-036 and were fixed within this task:

| Point | Change | Where |
|---|---|---|
| Relationship lines to other models are missing | Every relationship of an entity drawn at a level is kept; a far end is drawn as its model's ring. 01/01 regains 7 relationships, 01/03 16, 01/05 17, 01/07 11 (the levels' data files change; the page files do not) | `edps-org-model-map` `level_data.py`, level data format |
| 01/01's entities stacked in a column, lines overlapping and hard to click | A box's items go in a grid whose columns and cells are chosen so that lines between items are short and run through no other item and cross as few lines as possible; entities are drawn towards the rings they link to; rings sit beside the entities their lines start from; lines end at the edges of their ends | `map-scene.js` |
| Bubbles to rounded rectangles, entities to rectangles | The focused model is a rounded rectangle filling the view; rings, sub-model icons and placeholders are small rounded rectangles with their names inside; entities are rectangles | `map-scene.js`, `map-page.js` |

Before and after: [map-level-01-01-before-walkthrough.png](../artifacts/Testing/map-level-01-01-before-walkthrough.png), [map-level-01-01.png](../artifacts/Testing/map-level-01-01.png); also [map-level-01.png](../artifacts/Testing/map-level-01.png), [map-level-01-05.png](../artifacts/Testing/map-level-01-05.png), [map-organization-level.png](../artifacts/Testing/map-organization-level.png).

Checked: on every level of this orgModel, at three window sizes, no line between two entities runs through another entity at the usual sizes (one each on 01/01 and 01/05 at the smallest size tried, 760×640). New tests: a box with a hub entity and three linked entities is never laid out as one column, its lines run through no entity and start at entity edges, at three sizes; every real level keeps its entity-to-entity lines clear; rings stay outside the focused model's outline. `edps-org-model-map` 72 tests, `edps-model-navigation` 41, `edps-process-navigator` all pass; run_suite 123/123; gates lint 45/45; gate S44 passed.

**Known limit.** A level whose entities relate to almost every other model (01/05: Domain Concepts and Org Model are organization master data) still shows many lines to the rings; they are now kept apart and each can be clicked.

**Round 2.** Starting from the root, everything looked good; double-clicking a level page in a sub-folder showed an empty map. Cause: the default browser, Safari, lets a page opened from `file://` load files only from its own folder and below, and a level page loads `shared/` from above it (R-019). Chrome has no such rule, which is why the headless Chrome checks passed. Browsing down from the root works because the tab keeps the root folder's permission. Options offered: self-contained level pages, level pages that forward to the root page, or document the limit. The owner chose to document it: the `edps-model-navigation` skill now says how to open a level page directly (Chrome, Edge, Firefox, or Safari with "Disable local file restrictions"). R-013 and R-014 hold in those browsers and when browsing down from the root in Safari.

**Sign-off (2026-12-25).** The owner: "The revised map is working as expected. All links are correct. I would like to sign them off". T14 complete.

## Dependencies

- T11 (Build this organization's pages and retire the root pages)
- T12 (Tests and gates for the per-level pages)
