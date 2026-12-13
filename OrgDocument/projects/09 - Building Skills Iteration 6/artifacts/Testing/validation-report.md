# Validation Report — PRJ-09 Building Skills Iteration 6

**Task**: T08 End-to-End Validation
**Date**: 2026-12-11
**Branch**: fix-model-hierarchy-naming
**Commits compared**: `c1e0cf1` is the last commit before PRJ-09 ("before"), and `cc8cf6a` has OrgDocument converted ("after"). Both sides were run from clean checkouts.

## Result

All seven success criteria pass.

| Criterion | Result | Evidence |
|---|---|---|
| SC-001 Model folders named by index only | ✅ Pass | [SC-001](#sc-001-model-folders-named-by-index-only) |
| SC-002 No information lost | ✅ Pass | [SC-002](#sc-002-no-information-lost) |
| SC-003 Every skill works with the new naming | ✅ Pass | [SC-003](#sc-003-every-skill-works-with-the-new-naming) |
| SC-004 migration-tools converts older trees | ✅ Pass | [SC-004](#sc-004-migration-tools-converts-older-trees) |
| SC-005 10 sub-model levels fit in 260 characters with a 100-character clone folder | ✅ Pass | [SC-005](#sc-005-10-sub-model-levels-fit-the-windows-path-limit) |
| SC-006 Every affected place recorded | ✅ Pass | [SC-006](#sc-006-every-affected-place-recorded) |
| SC-007 Model names in main.md and a generated index | ✅ Pass | [SC-007](#sc-007-model-names-in-mainmd-and-a-generated-index) |

## SC-001 Model folders named by index only

- Every folder under `OrgDocument/orgModel` and PRJ-08's `Sample Data/test-orgModel` was searched for old names. No folder is named `NN - Name` or `NN-NameBoundary`.
- The same search finds no old-named folder anywhere in `.github/skills`. The fixture and example trees there were converted in T04.
- There are 5 model folders: `orgModel/01`, `02`, `03`, `test-orgModel/01` and `01/01`. All are named by number only.
- Project folders keep their `NN - Name` form (DD-006).

## SC-002 No information lost

Evidence is in [T07-conversion-report.md](T07-conversion-report.md):
- All 6 model names are kept.
- No relative link broke: 1085 links before, 1100 after. The broken links that remain were all broken before the conversion, and 6 example links are no longer broken.
- `linked_orgmodel` in every project points to the new folder.

**Map data.** For both trees, the Org Model Map data was built from the before and after checkouts and compared field by field. Every model, boundary, entity and relationship has the same id, name and content. Only source paths and metadata timestamps differ.

| Tree | Models | Boundaries | Entities | Relationships |
|---|---|---|---|---|
| `OrgDocument/orgModel` | 4 | 8 | 12 | 9 |
| PRJ-08 `test-orgModel` | 3 | 3 | 3 | 6 |

**Map pages.** PRJ-08's `org-model-map.html` and `org-model-map-test.html` were rebuilt from the converted trees in T07. Apart from paths and timestamps they are unchanged.

## SC-003 Every skill works with the new naming

| Check | Before | After |
|---|---|---|
| Integration suite (`run_suite.py`) | 99/99 | 101/101 (2 new checks for migration-tools scripts) |
| Gates: every skill gate (43) × every existing project 01–08, with its linked process | 344 runs | 344 runs, identical status and failing checks for every run |
| Gate lint | — | 43/43 clean |
| Skill unit tests | — | All pass: orchestrator 30, hierarchy-management 33, hierarchy-validation 15, migration-tools 9, model-validatealignment 45, org-model-map 27, screen-generatemockup 7 |

**What "identical" means here.** The 344 gate runs include 144 failures and 26 incomplete results, and these are the same before and after. They come from gates run against projects that never used those skills; the change neither caused nor fixed any of them.

When the after side was first run in the working copy, one result differed: project 02's `project_structure_exists`. The cause was empty folders that git does not track. Run from a clean checkout, all 344 results match.

**Hierarchy skills on the converted trees** (`orgModel/01`, `02`, `03`, and `test-orgModel/01`):
- **`build_metadata.py --check`:** UNCHANGED for each tree. Only the `Placeholder` template warnings remain on `02` and `03`, which existed before.
- **`check_box_boundaries.py`:** HX-6 PASS for each tree.
- **`check_path_length.py`:** HN-5 PASS.
- **`validate_alignment.py --root`:**
  - On `test-orgModel` it gives the same result before and after: one boundary, `BND-01-RecipeWorkflow`, status NEEDS_CLARIFICATION, and the same finding (`boundary_type` not declared). Only the path and the hash of `main.md` changed.
  - On `orgModel` it reports no boundary folders, both before and after.
- **`run_fixtures.py`:** all 5 alignment fixtures match their expected reports.
- **Folder recognition:** a sub-model folder is recognised as exactly two digits. This is covered by hierarchy-management's builder and tests (T03) and HN-1 `^\d{2}$` (T04).

## SC-004 migration-tools converts older trees

`convert_naming.py` was used for the real conversion in T07:
- **orgModel:** 3 renames.
- **PRJ-08 sample:** 2 renames and 21 other changes.

All post-apply checks passed, and a second run changed nothing. Its 9 unit tests convert an old-named three-level tree into, file for file, the tree hierarchy-management builds for a new project. See [T06 dry runs](T06-dry-run-orgModel.md) and [T07-conversion-report.md](T07-conversion-report.md).

## SC-005 10 sub-model levels fit the Windows path limit

**Setup:** a model tree was built the way hierarchy-management builds one, under a clone folder exactly 100 characters long.
- It has one process and 10 nested sub-model levels.
- Each level holds the full set of model files: `main.md`, `process.md`, `collaboration.md`, `domain-model.md`, `vocabulary.md`, `test-case-list.md`, the use-case and UI models, and `boundary-validation-report.json`.
- It also holds `test-cases/tc-01-01-…-001.md`, whose id grows with depth, and `use-case-scripts/UC-001-[slug].md`.

**Results:**

| Measure | Result |
|---|---|
| Builder | `created`, no warnings; 10 sub-model folders in metadata, deepest `01/01/01/01/01/01/01/01/01/01` |
| Files | 204 |
| Longest real absolute path | **226 characters**, at most 259 allowed: `…/OrgDocument/orgModel/01/01/01/01/01/01/01/01/01/01/01/use-case-scripts/UC-001-submit-and-route-the-request-to-coordination.md` |
| HN-5 (`check_path_length.py`) | PASS, 0 errors, 0 warnings; 8 more sub-model levels fit |
| HX-6, `build_metadata.py --check` | PASS, UNCHANGED |
| Generated index | `hierarchy-index.md` lists all 11 models by number path and name |
| Org Model Map | Builds all 12 models (Organisation plus 11). Its 11 warnings are expected, because the fixture's domain models are empty stubs |
| Same tree with the old folder names | 593 characters |

DD-010 means no depth limit is enforced; HN-5 reports how many levels still fit instead.

**First attempt.** The first attempt named use-case scripts after the full model path. That gave 3 HN-5 warnings for files longer than 80 characters inside a model folder. `usecase-generatemodel` actually names scripts `UC-[###]-[slug].md`, per boundary, so the test was rerun with the real naming.

## SC-006 Every affected place recorded

- **Inventory (T01):** [inventory.md](../Analysis/inventory.md) lists every skill, document and tree affected by the naming change. M1 was reviewed against it.
- **T04 report:** [T04-skills-update-report.md](T04-skills-update-report.md) records the changes in each skill.
- **T07 report:** [T07-conversion-report.md](T07-conversion-report.md) records:
  - every change in OrgDocument;
  - the text updated by hand;
  - what was left as written in records of finished work (DD-007).

## SC-007 Model names in main.md and a generated index

- All 5 model folders have a `main.md` whose first heading is `# NN - Name`.
- `hierarchy-index.md` and `hierarchy-index.json` exist in `OrgDocument/orgModel` and in `test-orgModel`.
- Every process folder (`orgModel/01`, `02`, `03`, `test-orgModel/01`) has a generated `hierarchy-index.md` listing number → name. All of them are written by `build_metadata.py`.

## Addendum 2026-12-12: Use-Case Script Names (SCOPE-CHG-001)

After completion, commit 4572c7b replaced PRJ-08's sample tree, and HN-5 failed on it: six use-case script paths were 262–266 characters (limit 259). DD-011 names scripts `UC-[###].md`; the skills, examples and fixtures were changed and the sample tree was converted with `convert_naming.py`.

| Check | Result |
|---|---|
| Converter on the sample tree | 14 scripts renamed, 33 links, 14 `script_ref` values and 28 text mentions updated; every check passes (links still resolve, names kept, second run changes nothing) |
| HN-5 on the sample tree | PASS; longest path 240 characters (was 266) |
| Unit tests | migration-tools 11 (2 new), model-validatealignment 46 (1 new), hierarchy-validation 15, hierarchy-management 33, org-model-map 27, orchestrator 30: all OK |
| `run_fixtures.py` | 5/5 |
| Suite | 101/101 |

SC-001 to SC-007 still pass.

## Addendum 2026-12-13: Test Output Location (SCOPE-CHG-002)

The owner found test material in the skill folders. Fixture inputs and worked examples stay with their skills; the 10 `generated-report.json/.md` files that `run_fixtures.py` rewrote inside `model-validatealignment/fixtures/` were run output and are removed (DD-012).

| Check | Result |
|---|---|
| `run_fixtures.py` with no options | 5/5 match; no file in the skill folder created or changed |
| `run_fixtures.py --out <folder outside the skill>` | 10 reports written there, none in the skill |
| `run_fixtures.py --out <folder inside the skill>` | Refused with an error |
| Unit tests | model-validatealignment 50 (4 new in `test_run_fixtures.py`), orchestrator 30: all OK |
| Suite | 102/102 (one more test module); the run leaves no report in `fixtures/` |
| Gate lint | 43/43 |
| PRJ-09 gates change-management, project-planning-tracking | PASSED |

SC-001 to SC-007 still pass.

## Not Covered

- **Windows itself was not tested.** The path lengths were measured on macOS, against the 260-character `MAX_PATH` rule, by counting the clone folder plus the repository-relative path. A real checkout on Windows is not part of this project.
- **Other branches are not converted.** They still use the old names. Convert each one with `migration-tools` after it merges, or merge this branch into it first (T07 risk).
