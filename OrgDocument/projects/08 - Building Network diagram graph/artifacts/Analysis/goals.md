# Goals Analysis

**Project**: PRJ-08

## Business Goal
Help people understand how the Org models fit together by letting them explore the model hierarchy, boundaries and cross-boundary relationships in an engaging, easy-to-use web page that stays in step with the Org model document.

## Success Criteria
- **SC-001**: Users can navigate the model hierarchy level by level in a model tree shown alongside the relationship view. *(Ref: R-002, R-007)*
- **SC-002**: For any model level, users can see its boundaries, submodels, entities and the relationships between entities. *(Ref: R-003, R-004, R-005, R-006)*
- **SC-003**: Users can focus on a model and drill down to an entity's properties. *(Ref: R-009, R-013)*
- **SC-004**: Users can select a link between entities in different boundaries and see both containing boundaries highlighted. *(Ref: R-014, R-015)*
- **SC-005**: While a model is in focus, related models, boundaries and relationship lines stay visible so context is not lost. *(Ref: R-010, R-011, R-012)*
- **SC-006**: Users can move from one model to another, and between the two views, without starting over. *(Ref: R-008, R-016)*
- **SC-007**: Users find the map engaging and easy to operate, and it shows no technical detail they do not need. *(Ref: R-017, R-018, R-019)*
- **SC-008**: When the Org model document changes, the web page can be brought up to date with little effort. *(Ref: R-020)*

## Key Performance Indicators
- None stated. The requirements give no measurable targets; see Open Questions.

## Constraints
- The Org Model Map is delivered as a web page. *(Ref: R-021)*
- The map's content comes from the Org model document's hierarchy and collaboration diagrams. *(Ref: R-001)*

## Assumptions
- The Org model document contains the levels, boundaries, submodels, entities, properties and relationships the map displays, in a form that can be read reliably. *(Ref: R-001, R-005, R-013, R-020)*
- The main users want to understand the model structure rather than edit it or study its technical detail. *(Ref: R-019)*

## Open Questions
- What format is the Org model document in? Answered 2026-12-10 (DD-004): the model tree comes from hierarchy-metadata.json, entities from collaboration.md, properties and relationships from domain-model.md. *(Ref: R-001, R-020)*
- How should changes to the Org model document reach the web page? Answered 2026-12-10 (DD-004, DD-008): hierarchy-metadata.json is refreshed by hierarchy-management, and re-running the build regenerates the single self-contained HTML page. *(Ref: R-021)*
- Which models count as "related" to a selected model? Answered 2026-12-10 (DD-006): parent, direct children and models linked by a relationship line; the rest shrink into one shared bubble per level. *(Ref: R-010)*
- Should selecting a model in one view also select it in the other view? Answered 2026-12-10 (DD-007): yes, one shared selection. *(Ref: R-008)*
- No measurable targets are stated. How will "game-like", "easy to operate", "not technically heavy" and "straightforward to update" be judged? Answered 2026-12-10 (DD-009): by project-owner sign-off at M3 and M6; no numeric targets were set. *(Ref: R-017, R-018, R-019, R-021)*
- Who are the intended users of the map, and what decisions or tasks will it help them with? *(Ref: R-001, R-019)*

---
**Traceability:** Extracted from requirements: R-001, R-002, R-003, R-004, R-005, R-006, R-007, R-008, R-009, R-010, R-011, R-012, R-013, R-014, R-015, R-016, R-017, R-018, R-019, R-020, R-021
**Generated:** 2026-12-10T00:00:00Z
