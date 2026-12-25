# Map Tests Tied to the Old Model 01

**Change ID**: SKILL-CHG-001  
**Date Created**: 2026-12-13  
**Status**: Implemented (2026-12-13)  
**Priority**: High  
**Requested By**: PRJ-10 T03 (suite check after rebuilding model 01)  
**Requirement**: R-042 (a skill that gets in the way of good modeling is recorded and decided)

## Summary
After T03 rebuilt model 01, the suite passes 101 of 102 checks. The failing check is `org-model-map/scripts/test_map_page.py`: three of its tests read the real `OrgDocument/orgModel` and break on the new model.

## Change Details

### Current State

| Test | Why it fails | Kind |
|---|---|---|
| `RealSceneTest.test_only_business_entities_are_drawn` | Looks up the process named "Skill Development Process" and ids starting `skill-development-process/`. Model 01 is now "EDPS Skill Development Process". | Test tied to old content |
| `UpdateStepTest.test_new_entity_reaches_the_page` | Inserts a new participant after the line for the `HR` ("HR / Learning Dept") entity, which D-1 removed. | Test tied to old content |
| `GhostTest.test_sample_fixture_and_real` (focus `edps-skill-development-process`) | With eight sub-models in one boundary box, the name under the `ChangeIntegration` sub-model icon ends 0.47 px below the box's bottom margin (493.23 against 492.76). | **A real layout defect** shown by the new model |

### Proposed State
- **Option A (recommended):** change the two content-tied tests so they find model 01 through `hierarchy-index.json` by folder and use any entity in its diagram, not fixed names; fix the layout so the sub-model names fit inside the box (for example, add a row's worth of padding when a box holds many sub-models). The tests then keep checking the real model without being tied to its wording.
- **Option B:** change only the two content-tied tests now; record the layout defect for PRJ-08 when it resumes, and accept 101/102 until then.
- **Option C:** leave the skill unchanged and accept the failing check until PRJ-08 resumes.

### Rationale
R-042 puts skill changes out of scope unless decided here, and R-043 puts PRJ-08's code out of scope. The map skill was built by PRJ-08 (On Hold). The model change is right; the tests and one layout rule are what break.

## Impact Analysis

| Affected | Impact |
|---|---|
| `.github/skills/edps-org-model-map/scripts/test_map_page.py` | Options A and B: two tests rewritten |
| `org-model-map` page layout code | Option A: sub-model name spacing in a box |
| PRJ-10 checks (R-035 to R-040) | The suite is one of the project's checks; until fixed it reports 101/102 |
| PRJ-08 | Option A touches its skill's code (R-043); B and C leave it for PRJ-08 |

## Decision
**Option A**, chosen by the owner on 2026-12-13 ("Option A"). This is a decided exception to R-042 and R-043.

## Implementation
- `test_map_page.py`: `RealSceneTest` finds process 01 by its folder in `hierarchy-index.json` and takes the id from its metadata; `UpdateStepTest` inserts the new participant after the first entity participant in model 01's diagram, whatever its name.
- `assets/map-scene.js`: a labelled sub-model icon now also moves up far enough that its name ends inside its cell (at least 15.5 px above the cell's bottom) when the cell is too short for the minimum icon size.
- Result: the org-model-map tests pass (35 tests), and the suite passes 102/102.
- PRJ-08's saved test pages in `artifacts/Testing/` keep the older copy of the layout code. They are dated evidence and are not rebuilt.

## Addendum (2026-12-13, T04) — Implemented

After T04 added the GitHub Issue entity to model 01/01, one more test in the same file fails: `GhostTest.test_cards_use_words` checks that relationship cards use words by rejecting any name matching `^[A-Z][a-z]+[A-Z]`. "GitHub Issue" is in words, but "GitHub" matches. The rule cannot tell a raw class name (no spaces, e.g. `GitHubIssue`) from a name in words that contains a brand with an inner capital.

**Proposed fix:** reject only a name that is one unbroken PascalCase word, `^[A-Z][a-z]+[A-Z][A-Za-z]*$`. A raw `GitHubIssue` or `TaskFile` still fails; "GitHub Issue" passes. One line in `test_map_page.py`. Approved by the owner on 2026-12-13 ("Yes, fix the test") and implemented; suite 102/102.
