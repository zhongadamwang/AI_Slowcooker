# T10 - Build the Relationship View

**Task ID**: T10  
**Phase**: Phase 3 - Map Web Page  
**Priority**: P0  
**Estimated Effort**: 4.95 person-days (PERT 3/4/8, confidence 71%)  
**Status**: Completed  
**Started**: 2026-12-11  
**Completed**: 2026-12-11  
**Actual Effort**: under 1 day  
**Assigned**: Unassigned  
**Category**: development  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-11

## Description

Render a level in the relationship view: model bubbles with their submodels, box boundaries, the business entities inside each boundary, and relationship lines between entities.

## Detailed Requirements

- **Requirements**: R-003, R-004, R-005, R-006 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-002 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] For a selected level, every box boundary, submodel and business entity from the data file is drawn — *Done when: Count check on two levels*
- [x] Every relationship between drawn entities appears as a line, including lines that cross boundaries — *Done when: Spot check against the data file*
- [x] Actor, boundary-stereotype and control participants are not drawn as entities (DD-002) — *Done when: Visual check on a diagram containing all four types*

## Deliverables

- Relationship view

## Dependencies

- T07 - Build the Map Data Builder
- T08 - Design the Map Interaction and Look

## Risks

- Dense levels clutter — *Mitigation: Apply the layout rules from T08 and test on the largest existing diagram*

## Outcome

- **Page**: [`build_map_page.py`](../../../../.github/skills/edps-org-model-map/scripts/build_map_page.py) writes one self-contained HTML file (DD-008) from the template and two scripts in the skill's [`assets/`](../../../../.github/skills/edps-org-model-map/assets/): `map-scene.js` lays out a level with no DOM, and `map-page.js` draws it as SVG. Built pages: [real orgModel](../artifacts/Testing/org-model-map.html) and [sample data](../artifacts/Testing/org-model-map-sample.html).
- **Criterion 1**: for every level of the sample data (4 levels), the real orgModel (2) and the test fixture (4), the drawn boxes, entities and submodels equal those of the level's models in the data file (`test_map_page.py`). In the browser, the real Level 1 shows 3 bubbles, 8 boxes and 12 entities.
- **Criterion 2**: every relationship whose two entities are drawn is in a line, including cross-boundary ones (Order Store ↔ Shipment) and lines between sibling bubbles (Check Result ↔ Stock Item at Level 2). Per DD-011 there is one line per pair of ends, and an entity in a deeper submodel is reached through the submodel's icon (Order Store ↔ Order Handling). The real orgModel has no two-ended relationship yet, so it draws no lines.
- **Criterion 3**: process 01's diagram has actor, boundary, control and entity participants; only its 12 entity participants are drawn (test and visual check).
- **Left for later tasks**: the model tree panel is empty until T09; selecting a model (T11), entities and lines (T12), and ghost chips and polish (T13). Entities show as dots in the level overview, where bubbles are small; their names appear on hover.
- **Tests**: 7 in `test_map_page.py` (scene checks run under Node.js and skip without it); integration suite 99/99.
