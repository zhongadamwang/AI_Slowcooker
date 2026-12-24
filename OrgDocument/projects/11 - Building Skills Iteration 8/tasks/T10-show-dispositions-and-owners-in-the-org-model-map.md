# T10 - Show Dispositions and Owners in the Org Model Map

**Task ID**: T10
**Phase**: Phase 3 - Checks, Gates and Consumers
**Priority**: P1
**Estimated Effort**: 2.13 person-days (PERT 1.25/2/3.5, confidence 70%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: development
**Created**: 2026-12-14
**Last Updated**: 2026-12-15  
**Started**: 2026-12-15  
**Completed**: 2026-12-15

## Description

Show a planned control as a placeholder node, and draw business entities under their owning sub-model, in the map data and the page.

## Detailed Requirements

- **Requirements**: R-034, R-035 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-007 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] build_map_data.py emits planned controls as placeholder nodes — *Done when: test_build_map_data.py*
- [x] Entities are placed under their owner when an owner is recorded — *Done when: Test with an owned class*
- [x] The page shows placeholder nodes distinctly — *Done when: Browser check of the built page, no console errors*

## Outcome

- Map data format 2.1 (2.0 is still read): a top-level `placeholders` list holds every control marked `planned` that has no sub-model yet; each model lists its placeholders, and each entity carries its `owner` and `placed_under` (the child sub-model or placeholder it is drawn under, if any).
- The page draws a placeholder as a dashed amber ring labelled "planned" with the control's name in italics; its card gives the rationale and the entities it owns. An owned entity sits beneath its owner's icon with a dotted tie, and its card says "Owned by …".
- map_format.py checks the new fields (placeholders unique and sorted, placement only under a submodel or placeholder of the entity's own model).
- Tests: org-model-map 46 (was 35), including 7 data and 4 scene tests for ownership; browser check of a page built from the owned fixture showed the placeholder, the owned entity beneath it and both cards, with no console errors. The check also led to scaling the "planned" label to the ring so it stays inside.
- The real orgModel still builds valid 2.1 with no placeholders or owners, as none are recorded until T13; the saved org-model-map.html (2.0) is rebuilt in T14.

## Deliverables

- `.github/skills/edps-org-model-map/scripts/build_map_data.py`
- `.github/skills/edps-org-model-map/references/map-data-format.md`
- `.github/skills/edps-org-model-map/assets/map-scene.js`

## Dependencies

- T02 - Read Dispositions and Owners in build_metadata.py

## Risks

- Map format change breaks the saved map — *Mitigation: Rebuild OrgDocument/orgModel/org-model-map.html in T14*
