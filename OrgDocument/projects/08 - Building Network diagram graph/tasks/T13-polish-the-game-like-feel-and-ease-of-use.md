# T13 - Polish the Game-like Feel and Ease of Use

**Task ID**: T13  
**Phase**: Phase 3 - Map Web Page  
**Priority**: P1  
**Estimated Effort**: 2.8 person-days (PERT 1.5/2/4.5, confidence 63%)  
**Status**: Completed  
**Assigned**: Unassigned  
**Category**: design  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-13  
**Completed**: 2026-12-13

## Description

Apply the transitions, feedback and visual style from T08 so the map feels active and game-like, while keeping it simple to operate and free of unneeded technical detail.

## Detailed Requirements

- **Requirements**: R-017, R-018, R-019 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-007 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] Every check agreed in T01 for R-017, R-018 and R-019 passes in a walkthrough — *Done when: Walkthrough results recorded* (2026-12-13: owner sign-off, DD-009; see Progress)
- [x] No raw file paths, JSON field names or stereotype codes appear in the page's default views — *Done when: Visual check* (2026-12-12: every model focused and every entity card opened on the real orgModel page, text scanned and screenshots checked; raw class names and types now shown in words, DD-014)

## Progress

**2026-12-12**
- Ghost chips (I-7, T08): a dashed chip per related class with no entity, joined to its entity by a dashed line; its card names the relationships and why the class is not on the map; it highlights nothing. Chips are placed just outside the entity's boundary, in the nearest free spot that covers no box, entity, ring, title or other chip, and inside the view.
- Submodel icons are sized and placed so that the name under the icon stays inside its box.
- Class names, property types and relationship labels in words (DD-014).
- Spring motion (the only game-like effect, T08) was already in place from T10; unchanged.
- Legend: not in the T08 design (map-design.md); the owner decided on 2026-12-12 to keep the design as it is, with no legend.
- Tests: `test_map_page.py` checks every focused model of the sample, fixture, real and test data: one chip per entity and class, no overlaps, inside the view, names in words, submodel names inside their box (32 tests pass).
- Remaining: the owner's walkthrough of R-017 to R-019 (criterion 1).

**2026-12-13**
- The eService Express test models showed one entity per level because each collaboration diagram had a single entity participant standing for a group of domain classes, named unlike any class (DD-002, DD-003). The owner kept DD-002 and chose to fix the sample: in `test-orgModel/02` the "Entries, Statements and Batches" participant became Pay Entry, Pay Statement and Pay Batch, and in `test-orgModel/03` "Job File" became Actual Volume, Change Request, Billing Record and Post-Job Report, each named after its domain class with its message split accordingly. Metadata and index refreshed; the test page now shows their properties and lines with no warnings.
- **Owner walkthrough (criterion 1)**: the owner worked through the finished page and signed off R-017 (game-like), R-018 (easy to operate) and R-019 (not technically heavy) as passing: "it is good for the modeling specifications for now. I approve to move forward." The sign-off holds for the current modeling specifications; the owner is still correcting other defects in the sample model data, and the map will be rebuilt from it (`build_map_page.py --refresh`) when that is done. Per DD-009 the results are carried into the T15 validation report, and R-017 to R-019 are looked at again at M6.

## Deliverables

- Polished page

## Dependencies

- T12 - Build Entity Properties and Cross-Boundary Highlighting

## Risks

- Polish expands without end — *Mitigation: Limit to the effects listed in T08*
