# T10 - Show Dispositions and Owners in the Org Model Map

**Task ID**: T10
**Phase**: Phase 3 - Checks, Gates and Consumers
**Priority**: P1
**Estimated Effort**: 2.13 person-days (PERT 1.25/2/3.5, confidence 70%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: development
**Created**: 2026-12-14
**Last Updated**: 2026-12-14

## Description

Show a planned control as a placeholder node, and draw business entities under their owning sub-model, in the map data and the page.

## Detailed Requirements

- **Requirements**: R-034, R-035 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-007 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] build_map_data.py emits planned controls as placeholder nodes — *Done when: test_build_map_data.py*
- [ ] Entities are placed under their owner when an owner is recorded — *Done when: Test with an owned class*
- [ ] The page shows placeholder nodes distinctly — *Done when: Browser check of the built page, no console errors*

## Deliverables

- `.github/skills/org-model-map/scripts/build_map_data.py`
- `.github/skills/org-model-map/references/map-data-format.md`
- `.github/skills/org-model-map/assets/map-scene.js`

## Dependencies

- T02 - Read Dispositions and Owners in build_metadata.py

## Risks

- Map format change breaks the saved map — *Mitigation: Rebuild OrgDocument/orgModel/org-model-map.html in T14*
