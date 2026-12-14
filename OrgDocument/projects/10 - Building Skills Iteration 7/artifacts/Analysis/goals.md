# Goals Analysis

## Business Goal
Make the organization's own process models an accurate, complete and navigable description of how it works, covering how people and AI agent skills take a project from request to release and how the skills are built, so that newcomers, the skills and the org model map can all rely on it.

## Success Criteria
- **SC-001**: Model 01 describes EDPS skill development only: the people-training content is gone and the model has eight child models, one per stage group, each decomposed from a control participant. *(Ref: R-007, R-008, R-014, R-015)*
- **SC-002**: UI prototype skill development is modeled in model 01's Design and Visualization child, and model 02 is a pointer to it. *(Ref: R-010, R-011)*
- **SC-003**: Model 03 is named Org Model Maintenance and Viewing and models the update, refresh and map-viewing cycle. *(Ref: R-012, R-013)*
- **SC-004**: Every model folder, at every level, meets the per-folder definition of done: filled main.md with sub-model links, real process steps with descriptions, one typed main collaboration diagram, a class for every entity, a complete vocabulary, a test case per step, and refreshed metadata. *(Ref: R-021, R-022, R-023, R-024, R-025, R-026, R-027, R-029, R-030, R-032, R-033, R-034)*
- **SC-005**: Every decomposed model has its boundary_type confirmed as software or non-software. *(Ref: R-019)*
- **SC-006**: hierarchy-validation reports no errors, edps-compliance passes, and build_metadata.py --index reports no invalid or old-naming models. *(Ref: R-035, R-036, R-037, R-003, R-004)*
- **SC-007**: The org model map builds with no "no class" warnings, shows at least 3 levels, and shows relationships joining entities across models. *(Ref: R-038, R-039, R-040, R-005)*
- **SC-008**: The owner walks through the org model map and agrees it describes the organization. *(Ref: R-041, R-001, R-002)*

## Key Performance Indicators
- "No class" warnings from the org model map build: target 0; At project completion (no date stated) *(Ref: R-038)*
- Levels shown in the org model map's model tree: target At least 3 (aim: 2 to 3 levels below the root); At project completion (no date stated) *(Ref: R-039, R-017)*
- hierarchy-validation errors on the whole tree: target 0; At project completion (no date stated) *(Ref: R-035)*
- Invalid or old-naming models reported by build_metadata.py --index: target 0; At project completion (no date stated) *(Ref: R-037)*
- Child models of model 01: target 8; At project completion (no date stated) *(Ref: R-014)*

## Constraints
- Model folder numbers 01, 02 and 03 are kept. *(Ref: R-006)*
- Participants are roles, skills, and external systems as boundaries; no named people. *(Ref: R-046)*
- Extra scenario diagrams use only participants from the main diagram. *(Ref: R-028)*
- Class diagrams include classDef styling. *(Ref: R-031)*
- A child model gets its own children only when its diagram has more than about 7 control steps or a step is a multi-skill workflow. *(Ref: R-016)*
- Skills are not changed; obstacles go through change-management. *(Ref: R-042)*
- PRJ-08's code, other organizations' models and PRJ-08's sample test models are not touched. *(Ref: R-043, R-044, R-045)*
- Models 02 and 03 have one level unless the depth rule calls for children. *(Ref: R-020)*

## Assumptions
- The Design and Visualization child of model 01 will need its own children. *(Ref: R-018)*
- The organization does not train people through learning paths and mentoring, so that content can be removed without a replacement model. *(Ref: R-008, R-009)*

## Open Questions
- How is "a newcomer can understand the organization" judged, beyond the owner's walkthrough? *(Ref: R-002, R-041)*
- What makes the map "useful", beyond the build checks? *(Ref: R-005)*
- Is "about 7 control steps" a firm limit for adding child models? *(Ref: R-016)*
- How many cross-model relationships are enough? *(Ref: R-040)*
- Who decides whether people-training content returns as model 04, and when? *(Ref: R-009)*
- No completion date is stated; when should the improved orgModel be ready? *(Ref: R-001)*

---
**Traceability:** Extracted from requirements: R-001 to R-046
**Generated:** 2026-12-13T16:30:00Z
