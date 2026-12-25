# Validation Report — Org Model Map

**Project**: PRJ-08
**Task**: T15 - End-to-End Validation
**Status**: Final — 2026-12-14; all owner checks recorded
**Date**: 2026-12-13 (drafted); 2026-12-14 (re-checked on the improved orgModel and made final)
**Branch**: `fix-model-hierarchy-naming`, after commit `4fc33da`
**For**: Milestone M6 (Release). M6 criterion: all success criteria SC-001 to SC-008 pass in this report, and the update step and guide are delivered.

## Summary

| Result | Success criteria |
|---|---|
| ✅ Pass | SC-001, SC-002, SC-003, SC-004, SC-005, SC-006, SC-007, SC-008 |
| ❌ Fail | None |

All 21 requirements trace to a passing check (R-021 since the owner's run of the update step, 2026-12-14). No requirement failed, so no change document or follow-up task is needed. Two orgModel content gaps were seen; they are not map faults (see [Observations](#observations)).

When the owner has run the update step and reviewed the guide, record both below and change the status to **Final**.

## How It Was Validated

| Evidence | What it covers | Result |
|---|---|---|
| **A** Automated tests, `org-model-map/scripts` (`python3 -m unittest discover -s .github/skills/edps-org-model-map/scripts -p "test_*.py"`) | Data builder, format checker, page assembly, and the page's layout and card logic run under Node.js on four data sets: the real orgModel, the eService Express test models, the invented sample data and a test fixture | 35 tests pass, none skipped (Node.js 26.1.0) |
| **B** Map data from the real orgModel | `build_map_data` on `OrgDocument/orgModel`, checked with `map_format.validate` | Valid. 4 models (Organisation and 3 processes), 2 levels, 8 boundaries, 12 entities, 9 relationships (1 joining two entities, crossing a boundary), 9 warnings |
| **C** Map data from the eService Express test models | Same, on `artifacts/Sample Data/test-orgModel` | Valid. 8 models, 6 levels (0 to 5), 8 boundaries, 11 entities, 20 relationships, 0 warnings |
| **D** Browser walkthrough of the built pages, 2026-12-13 | `artifacts/Testing/org-model-map.html` and `org-model-map-test.html`, opened from disk in a browser | See the checks below; no console errors |
| **E** Owner walkthroughs (DD-009) | M3 on the mockup (2026-12-11, two rounds, [map-design-feedback.md](../Documentation/map-design-feedback.md)); T13 on the finished page (2026-12-13) | R-017, R-018 and R-019 pass |
| **F** Update step (T14) | `build_map_page.py --refresh`, in `UpdateStepTest` and followed from the guide in a fresh copy of the repository | An entity added to a `collaboration.md` reaches the page |
| **G** Skill suite, lint and gates | `run_suite.py`, `run_gate.py --lint`, gates `project-planning-tracking` and `org-model-map` | 102/102, 43/43, both PASSED |

### Browser walkthrough (D)

| # | Action | Seen |
|---|---|---|
| D1 | Open the real page | Model tree on the left, relationship view on the right; the Organisation bubble focused with the three processes inside it |
| D2 | Click "Skill Development Process" in the tree | The bubble springs to the centre and grows; the Organisation ring at the top, the two other processes as rings at the sides; the tree row highlighted; its 8 boundaries with their entities, lines and ghost chips drawn |
| D3 | Click the line Hierarchy Metadata ↔ Org Model | The line turns pink and thick; exactly two boundaries outlined (Hierarchy Management System, Change Management Pipeline); the card gives "Hierarchy Metadata — describes → Org Model" and names both boundaries |
| D4 | Esc, then click the Hierarchy Metadata entity | The card lists six properties with their kinds in words (for example *nodes*, "list of Process Node") and four relationships in words |
| D5 | Esc, then click the "Network Diagram Graph Process" ring | That process is focused and the tree selection follows it; no reload, nothing reset |
| D6 | Open the test page, click "Cementing Service Operations" | Four entities in its boundary; the Level 2 submodel drawn inside that boundary; dashed "Job" chips for a class with no entity; level tabs 0 to 5 |
| D7 | Click "Operations Variable Pay" | Pay Entry, Pay Statement and Pay Batch with the lines between them and their ghost chips |

## Success Criteria

| SC | Criterion | Result | Evidence |
|---|---|---|---|
| SC-001 | Users can navigate the model hierarchy level by level in a model tree shown alongside the relationship view | ✅ Pass | A: `TreeTest` (every model under its level, nested by parent). D1, D2, D6: tree beside the view, levels 0 to 5 on the test page |
| SC-002 | For any model level, users can see its boundaries, submodels, entities and the relationships between entities | ✅ Pass | A: `SceneChecks` on every level of four data sets (every boundary, entity and submodel drawn; every relationship between drawn entities on a line; entities inside their boundary). D2, D6 |
| SC-003 | Users can focus on a model and drill down to an entity's properties | ✅ Pass | A: `FocusChecks`; `PickChecks` (a card's properties equal the attributes of the entity's class, read straight from `domain-model.md`). D2, D4 |
| SC-004 | Users can select a link between entities in different boundaries and see both containing boundaries highlighted | ✅ Pass | A: `PickChecks` (exactly the boundaries of the crossing relationship's two entities are highlighted; same-boundary lines highlight none). D3 |
| SC-005 | While a model is in focus, related models, boundaries and relationship lines stay visible | ✅ Pass | A: `FocusChecks` (parent, siblings and related branches as rings; every boundary of the shown models drawn; every relationship of the focused model's entities on exactly one line). D2 |
| SC-006 | Users can move from one model to another, and between the two views, without starting over | ✅ Pass | D2 (tree → view), D5 (ring → focus, tree follows). Shared selection DD-007, T09 and T11 criteria |
| SC-007 | Users find the map engaging and easy to operate, and it shows no technical detail they do not need | ✅ Pass | E: owner sign-off of R-017 to R-019 at M3 and at T13 (2026-12-13, "good for the modeling specifications for now"). A: `GhostTest.test_cards_use_words` (no raw class names in cards) |
| SC-008 | When the Org model document changes, the web page can be brought up to date with little effort | ✅ Pass | F: one command, shown end to end; the owner ran it and found the map right (2026-12-14, DD-009) |

## Requirement Traceability

| Req | Requirement (short) | Check | Result |
|---|---|---|---|
| R-001 | Hierarchy and collaboration diagrams as an interactive, navigable map | B, C, D1–D7; `RealOrgModelTest`, `FixtureTest.test_everything_in_the_metadata_appears` | ✅ Pass |
| R-002 | Hierarchy view: a model tree in levels | `TreeTest`; D1 | ✅ Pass |
| R-003 | Relationship view shows each level's boundaries | `SceneChecks`; D2 | ✅ Pass |
| R-004 | … its submodels | `SceneChecks`, `FocusChecks` (submodels inside the focused model); D6 | ✅ Pass |
| R-005 | … its entities | `SceneChecks`; `RealSceneTest.test_only_business_entities_are_drawn` (DD-002); D2 | ✅ Pass |
| R-006 | … the relationships between entities | `SceneChecks`; `FixtureTest.test_relationships_equal_class_diagram`; D2, D7 | ✅ Pass |
| R-007 | Tree shown alongside the relationship view | D1; T09 criterion 2 | ✅ Pass |
| R-008 | The two views navigate the same landscape | D2, D5 (one shared selection, DD-007); T11 criterion 4 | ✅ Pass |
| R-009 | Selecting a model enlarges its bubble | `FocusChecks` (one focus bubble); D2 | ✅ Pass |
| R-010 | Related models shrink into a shared level | `FocusChecks` (rings exactly as DD-011 defines, each under a third of the focus radius) | ✅ Pass |
| R-011 | Boundaries stay visible while a model is selected | `FocusChecks`; D2 | ✅ Pass |
| R-012 | Relationship lines stay visible while a model is selected | `FocusChecks`; D2 | ✅ Pass |
| R-013 | Selecting an entity reveals its properties | `PickChecks`; `FixtureTest.test_properties_equal_class_attributes`; D4 | ✅ Pass |
| R-014 | A cross-boundary link is selectable | `PickChecks`; D3 | ✅ Pass |
| R-015 | Selecting it highlights both containing boundaries | `PickChecks`; D3 | ✅ Pass |
| R-016 | Exploring continues by selecting another model | D5; T11 criterion 3 | ✅ Pass |
| R-017 | Active, game-like interaction | E (spring motion, the only game-like effect by owner decision, T08) | ✅ Pass (owner) |
| R-018 | Easy to operate | E; D1–D7 (every state one or two clicks away; Esc clears) | ✅ Pass (owner) |
| R-019 | Structure clearer without unneeded technical detail | E; `GhostTest` (names and types in words, DD-014); T13 criterion 2 (no paths, field names or stereotype codes) | ✅ Pass (owner) |
| R-020 | Delivered as a web page | `PageTest.test_page_embeds_data_and_scripts` (one self-contained HTML file, no external scripts, DD-008); D1 (opens from disk) | ✅ Pass |
| R-021 | Straightforward to update when the Org model changes | F: `UpdateStepTest`, fresh-copy run; guide's maintainer section | ✅ Pass: owner's run 2026-12-14 (DD-009) |

## Observations

These were gaps in the orgModel content, not in the map. The map reported them as designed. None blocks M6, and PRJ-10 has since resolved all three.

| # | Seen | Why | Possible action |
|---|---|---|---|
| O-1 | 9 of the 12 entities in the real orgModel show "No properties recorded yet" (the build lists them as warnings) | Process 01's `domain-model.md` has no class named after those participants (DD-003) | **Resolved by PRJ-10** (2026-12-14): all 50 entities now have a class |
| O-2 | Process 03 (Network Diagram Graph Process) is an empty bubble | Its `collaboration.md` still holds only the template placeholder participant | **Resolved by PRJ-10**: model 03 is now Org Model Maintenance and Viewing, with 5 entities |
| O-3 | The real orgModel has only two levels and one relationship joining two entities | It is still small. Deeper nesting and more kinds of lines were validated on the test models and the sample data | **Resolved by PRJ-10**: 4 levels, 31 relationships join entities in different models |

## Re-check on the Improved orgModel (2026-12-14)

PRJ-10 rebuilt the real orgModel while this project was on hold. Checks B and D2 were repeated on it; the evidence above describes the model as it was on 2026-12-13.

| Check | Result |
|---|---|
| **B** Map data from the real orgModel | Valid. 15 models on 4 levels, 14 boundaries, 50 entities (50 with a class), 82 relationships (31 across models), **0 warnings** |
| **D2** on the new model | Clicking "EDPS Skill Development Process" in the tree springs it to the centre; the Organisation ring at the top, models 02 and 03 as rings at the sides; its 8 child models drawn inside its boundary with their entities and lines |
| Automated checks | Integration suite 102/102, including `test_map_page.py` (its real-data tests were changed to find model 01 by folder in PRJ-10 SKILL-CHG-001) |

The map page is now kept at [`OrgDocument/orgModel/org-model-map.html`](../../../../orgModel/org-model-map.html); the guide's update step builds it there.

## Owner Checks

| Check | Covers | How | Result |
|---|---|---|---|
| Run the update step once, following the guide's "Keeping the Map Up to Date" | SC-008, R-021 (T14 criterion 2) | Edit the orgModel (or not), run the one command, open the page | ✅ 2026-12-14. Owner: "I ran the update step and the map looks right" |
| Review the guide's "Using the Map" section | T16 criterion 1 (M6 deliverable) | Read [org-model-map-guide.md](../Documentation/org-model-map-guide.md) | ✅ 2026-12-14. Owner: "The guide's user section is fine" |

## Conclusion

All success criteria SC-001 to SC-008 pass, all 21 requirements trace to a passing check, and the update step and the guide are delivered: the M6 criterion is met (2026-12-14).
