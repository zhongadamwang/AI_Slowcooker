# Goals Analysis

## Business Goal
Keep the organisation's model documents usable on Windows as model hierarchies grow deeper, by switching to short index-only model folder names without losing information, and bring the existing documents, the skills and older document trees onto the new naming.

## Success Criteria
- **SC-001**: Every model folder in OrgDocument (process folders and sub-model folders) is named by its 2-digit index only *(Ref: R-002, R-006, R-010, R-013)*
- **SC-002**: No information is lost by the rename: every model's name and every reference that used a folder name can still be found after the change *(Ref: R-003, R-012)*
- **SC-003**: Every skill that creates, reads or refers to model folders works with the new naming and recognises a sub-model folder as exactly two digits *(Ref: R-007, R-011)*
- **SC-004**: The extended migration-tools skill converts a document tree made with earlier skill versions to the new naming *(Ref: R-008, R-014)*
- **SC-005**: A model hierarchy 10 sub-model levels deep fits within the 260-character Windows path limit when the repository is cloned to a folder path of up to 100 characters *(Ref: R-001, R-016)*
- **SC-006**: A review of the whole OrgDocument folder records every place affected by the naming change *(Ref: R-005)*
- **SC-007**: Every model folder's main.md starts with the model's number and name, and a generated index lists number → name for the whole tree *(Ref: R-009, R-015)*

## Key Performance Indicators
- Sub-model levels that fit within the Windows path limit: at least 10 levels, with a clone folder path of up to 100 characters, at project completion *(Ref: R-016)*

## Constraints
- Windows path length limit (260 characters for a full path) *(Ref: R-001)*
- Sub-model and process folders use the 2-digit index only *(Ref: R-010, R-013)*
- Conversion of older trees extends migration-tools rather than adding a new skill *(Ref: R-014)*
- Project folders keep their names; only model folders are renamed *(Ref: R-017)*
- Hierarchy depth is not limited; only actual path length is checked *(Ref: R-018)*

## Assumptions
- Everything a folder name carries today (such as the model name) is already held in the metadata files *(Ref: R-004)*

## Open Questions
- Is any ID, link or tool output derived from a folder name (hierarchy-index.json, org-model-map ids, links from project documents into orgModel)? R-004 must be verified *(Ref: R-004, R-003)*

---
**Traceability:** Extracted from requirements: R-001 to R-018
**Generated:** 2026-12-11T00:00:00Z
