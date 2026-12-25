# Goals Analysis

## Business Goal
Let people who do not read sequence diagrams see how the organization's processes run: each process level plays as a game-style scene in which figures for the participants pass inputs and deliverables to each other, beside the org model map's structural overview.

## Success Criteria
- SC-001: Every process listed in hierarchy-index.json, at every level, can be opened and played as a scene, and the organization's domain model supplies the shared items. *(Ref: R-011, R-012, R-019)*
- SC-002: Every message of a scene can be stepped through, forward and back, with its caption and, for an input or deliverable, the moving item drawn with its entity's icon. *(Ref: R-006, R-007, R-018, R-020, R-022)*
- SC-003: Each participant is drawn with the figure for its stereotype and role, from the organization's own set of SVG drawings, designed from its context and model. *(Ref: R-004, R-005, R-015, R-021)*
- SC-004: The navigator is one HTML page that opens in a browser with no server. *(Ref: R-016)*
- SC-005: From any scene the user reaches the model's flow, domain model and sub-processes, and the same model on the org model map; the map links back to the scene. *(Ref: R-013, R-014, R-017)*
- SC-006: A walkthrough with the owner, as the stakeholder audience, confirms the scenes give a real-life feel of the process running. *(Ref: R-002, R-003, R-008)*

## Key Performance Indicators
- None: the requirements set no measurable targets.

## Constraints
- The orgModel is the only source, read as it is; the models are not changed for the navigator. *(Ref: R-011, R-018)*
- One self-contained HTML page, no server. *(Ref: R-016)*
- Figures and icons are SVG designed for each organization, kept with its org model and built into the page; a neutral default is used until then. *(Ref: R-021, CHG-003)*
- The navigator complements the org model map and does not replace it. *(Ref: R-014, R-017)*

## Assumptions
- Collaboration diagrams keep the convention that a control reads or writes an entity with a message starting Read, Write, Update or Create; Update and Create are deliverables like Write. *(Ref: R-018)*
- In solo mode the owner stands in for the stakeholder audience when the scenes are reviewed. *(Ref: R-008, R-016)*
- Animation is optional (R-009 says may); step-through playback is the required way of showing a process run. *(Ref: R-009, R-010, R-020)*

## Open Questions
None. The one open question (how alt/else, opt and loop blocks are played) was answered on 2026-12-24 in T15: the viewer picks a branch, with defaults; see the [scene design note](../Design/scene-design.md#branches-and-repeats). *(Ref: R-019, R-020)*

---
**Traceability:** Extracted from requirements: R-001 to R-022
**Generated:** 2026-12-24T00:00:00Z
