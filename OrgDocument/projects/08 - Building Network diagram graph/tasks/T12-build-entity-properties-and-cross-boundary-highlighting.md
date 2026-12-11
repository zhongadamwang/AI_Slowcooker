# T12 - Build Entity Properties and Cross-Boundary Highlighting

**Task ID**: T12  
**Phase**: Phase 3 - Map Web Page  
**Priority**: P0  
**Estimated Effort**: 2.25 person-days (PERT 1.5/2/4, confidence 84%)  
**Status**: Completed  
**Started**: 2026-12-11  
**Completed**: 2026-12-11  
**Actual Effort**: under 1 day  
**Assigned**: Unassigned  
**Category**: development  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-11

## Description

Selecting a business entity reveals its properties; selecting a link between entities in different boundaries highlights both containing boundaries.

## Detailed Requirements

- **Requirements**: R-013, R-014, R-015 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-003, SC-004 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] Selecting an entity shows exactly the attributes of its matching domain-model class — *Done when: Checked on three entities*
- [x] A relationship line between entities in different boundaries can be selected — *Done when: UI test*
- [x] Selecting such a line highlights both boundaries that contain its two entities, and only those — *Done when: UI test*
- [x] Lines between entities in the same boundary do not trigger boundary highlighting — *Done when: UI test*

## Deliverables

- Properties panel
- Cross-boundary highlighting

## Dependencies

- T11 - Build Focus and Exploration

## Risks

- Thin lines are hard to click — *Mitigation: Use a wider invisible hit area per T08*

## Outcome

- **Code**: `entityCard`, `lineCard` and `highlightFor` in [`map-scene.js`](../../../../.github/skills/org-model-map/assets/map-scene.js); the card panel, clickable entities and lines, and highlighting in [`map-page.js`](../../../../.github/skills/org-model-map/assets/map-page.js). Esc, the × button or a click elsewhere clears the card; a second Esc goes to the level overview.
- **Criterion 1**: clicking an entity in the focused model opens a card with its box, its model, its domain-model class attributes (name and type) and its relationships. `PickTest` checks every entity of the sample, the fixture and the real orgModel; for the two real entities with a class (*Hierarchy Metadata*, *Assessment Report*) it reads the class straight from `domain-model.md`, independent of the builder. In the browser, *Discount* shows `percent` (Decimal) and `valid_until` (Date), the same as the test expects.
- **Criterion 2**: every line has a wide invisible hit area and opens a card listing all its relationships. In the browser, clicking the *Discount ↔ Warehouse* line selected it.
- **Criterion 3**: that line highlighted exactly *Price Rules* and *Dispatch* (inside the Warehouse ring, which is highlighted too) and named them in the card. The test checks every line of every focused and level view: the highlighted boxes are exactly those holding the two entities of its cross-boundary relationships.
- **Criterion 4**: the *Discount ↔ Price Rules* line highlighted nothing, and its card says both ends are in *Price Rules* (browser and test).
- **Note**: a line that stands for several relationships (DD-011) highlights the boxes of all its cross-boundary relationships.
- **Tests**: `test_map_page.py` has 13 tests (2 new). No console errors.
- **Real data (2026-12-11)**: at the owner's request, the example relationship `HierarchyMetadata --> OrgModel : describes` and class `OrgModel` (`+root_folder: String`) were added to [01 - Skill Development Process/domain-model.md](../../../orgModel/01%20-%20Skill%20Development%20Process/domain-model.md), giving the real orgModel its first relationship between two business entities in different boxes. On the rebuilt real page, focusing *Skill Development Process* and clicking the *Hierarchy Metadata ↔ Org Model* line highlighted exactly *Hierarchy Management System* and *Change Management Pipeline*; the *Org Model* card shows `root_folder` (String).
- **Left for T13**: ghost chips for single-ended relationships and the final polish.
