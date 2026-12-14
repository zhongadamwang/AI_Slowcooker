# Inventory of Model Folder Naming Dependencies (T01)

**Project**: PRJ-09  
**Task**: [T01](../../tasks/T01-inventory-naming-dependencies.md)  
**Date**: 2026-12-11  
**Scope**: `.github/skills` and `OrgDocument` on branch `fix-model-hierarchy-naming`

Every place that builds, parses, stores or links to a model folder name, and whether each piece of information a folder name carries today is also held somewhere else (R-004). Model folders are process folders `[NN] - [Process Name]` and sub-model folders `[NN]-[Name]Boundary`; project folders are out of scope (DD-006).

## Summary

- **Scripts**: 4 scripts depend on model folder names; 2 of them derive information from the name (gaps G-1 and G-2 below). The others take folder paths as given and need no change.
- **Skill documentation**: 30 files in 15 skills and the skills README describe or show the old names (plus kebab-case example trees in 3 skills); `hierarchy-management`, `project-document-management`, `orgmodel-update` and the `org-model-map` format reference carry most of them.
- **Gates**: `hierarchy-management/gate.json` matches sub-model folders with the patterns `*-*Boundary/` and `*Boundary/` and checks `main.md` links with a `NN-…Boundary` pattern.
- **OrgDocument**: 3 live model trees (orgModel processes 01–03, with no sub-models yet) and one sample tree in PRJ-08 with one sub-model. 35 files link into model folders and 106 files mention model folder names (744 mentions), most of them in records of finished work.
- **R-004 (no information is lost)**: holds for every existing tree, but with five gaps (G-1 to G-5) that T02 must close before the rename.
- **Longest path today**: 183 characters from the repository root.

## 1. Scripts

| File | What depends on the folder name | Change needed |
|---|---|---|
| `hierarchy-management/scripts/build_metadata.py` | `BOUNDARY_FOLDER = ^\d{2}-(Name)Boundary$` recognises sub-model folders. A sub-folder is matched to its parent participant by, in order: the `%% Decomposition:` comment, `folder-creation.log`, the `folder` recorded in the existing metadata, and finally **the name inside the folder name** (G-2). For a new process, `root_process.name` and `root_process.id` are **derived from the process folder name** (G-1); existing values are kept. Writes `root_process.folder`, node `folder` and `decomposition_link`, and the index's `folder` and `metadata` paths. | Yes (T03) |
| `model-validatealignment/scripts/alignment_loader.py` | A boundary's id falls back to **its folder name** when `main.md` has no `Boundary ID` field; two boundaries with the same id are an error. With index-only names, `01` repeats at every level (G-3). | Yes (T04) |
| `org-model-map/scripts/build_map_data.py` | Model and entity ids come from `root_process.id` and node keys in the metadata, not from folder names. Reads folders only through the paths in `hierarchy-index.json` and the metadata. Source paths shown on the page are folder paths. | No code change; rebuild PRJ-08 pages after conversion (T08) |
| `hierarchy-validation/scripts/check_box_boundaries.py` | Takes the process folder as given; reads `source_diagram` paths from the metadata. | No |
| `edps-workflow-orchestrator/scripts/run_gate.py` | Generic `folder_pattern` support; patterns come from each gate.json. | No (gate.json changes only) |
| `edps-workflow-orchestrator/scripts/test_run_gate.py`, `hierarchy-management/scripts/test_build_metadata.py`, `hierarchy-validation/scripts/test_check_box_boundaries.py`, `org-model-map/scripts/test_build_map_data.py`, `org-model-map/scripts/test_map_page.py` | Fixtures and expected values use old folder names. | Yes, with the scripts (T03, T04) |

`migration-tools` has no scripts today; T06 adds one.

## 2. Gates

| File | Dependency |
|---|---|
| `hierarchy-management/gate.json` | `folder_pattern: *-*Boundary/`; artifact paths `{process}/*Boundary/…`; `main.md` must contain a link matching `\[\d+-.*Boundary\]\(\d+-.*Boundary/main\.md\)` |
| `documentation-automation`, `usecase-generatemodel` and others | Use `{process}` and `{boundary}` placeholders only; no name pattern |

## 3. Skill Documentation, Examples and Fixtures

Files that describe or show `[NN]-[Name]Boundary` or `[NN] - [Process Name]` model folders (count of matching lines):

| Skill | Files |
|---|---|
| `hierarchy-management` | SKILL.md (16), references/hierarchy-metadata-schema.md (14), references/decomposition-patterns.md (7), gate.json (6), references/build-refresh.md (2), references/navigation.md (2), references/scale-management.md (2), scripts (see §1) |
| `project-document-management` | SKILL.md (20): hierarchical archetype layout, Step 6 boundary folders, naming conventions, structure validation |
| `orgmodel-update` | SKILL.md (13), references/document-templates.md (1) |
| `org-model-map` | references/map-data-format.md (11, examples of `folder` and source paths), tests (see §1) |
| `change-impact-analysis` | SKILL.md (6) |
| `documentation-automation` | SKILL.md (5) |
| `hierarchy-validation` | SKILL.md (4), test (see §1) |
| `edps-compliance` | SKILL.md (2) |
| `screen-generateinventory` | SKILL.md (2) |
| `model-validatealignment` | SKILL.md (1), references/cross-model-alignment-contract.md (2); its examples and fixtures (30 files) use illustrative kebab-case boundary folders such as `root-boundary/child-software-boundary/` (see G-5) |
| `usecase-generatemodel, ui-generatemodel` | examples/three-level-worked-example (4 files each), same kebab-case folders |
| `domain-alignentities` | SKILL.md (1, plus a kebab-case scope example) |
| `diagram-generatecollaboration, screen-generatelayout, ui-generatemodel` | SKILL.md (1 each) |
| `edps-workflow-orchestrator` | references/gate-schema.md (1), test (see §1) |
| `migration-tools` | No mention today; gains the conversion (T06) |
| `skills README` | `.github/skills/README.md` (2) |

Who creates model folders: `hierarchy-management` (decompose operation, writes the `%% Decomposition:` comment and `folder-creation.log`) and `project-document-management` (process folders for every archetype, boundary folders for the hierarchical archetype).

## 4. OrgDocument

### Model trees

| Tree | Model folders | Metadata |
|---|---|---|
| `OrgDocument/orgModel` | `01 - Skill Development Process`, `02 - UI Prototype Skill Development Process`, `03 - Network Diagram Graph Process`; no sub-models | schema 1.3 per process; `hierarchy-index.json` lists `folder` and `metadata` paths |
| PRJ-08 `artifacts/Sample Data/test-orgModel` | `01 - eService Express Operations` and its sub-model `01-RecipeWorkflowBoundary` | schema 1.3; node `RecipeWorkflow` has `folder` and `decomposition_link`; `hierarchy-index.json`; also a per-process `hierarchy-index.md` |
| PRJ-03 `artifacts/Testing/T22-fixtures/tc-001…tc-003/orgmodel-folder` | Test fixtures named `orgmodel-folder`; no numbered model folders | older schema without `root_process` |

`OrgDocument/orgModel/01 - Skill Development Process 2` was an empty folder that git did not track; it was deleted (DD-009).

### Other references to model folders

- `project-metadata.json` `linked_orgmodel` in PRJ-01, PRJ-06 and PRJ-08 holds a process folder path.
- The process `main.md` files in `orgModel` and `OrgDocument/instructions.md` link into model folders.

| Area | Files linking into model folders | Files mentioning model folder names | Mentions |
|---|---|---|---|
| 08 - Building Network diagram graph | 15 | 26 | 342 |
| 03 - Building Skills Iteration 2 | 6 | 33 | 256 |
| 01 - Building Skills | 3 | 14 | 42 |
| 09 - Building Skills Iteration 6 | 0 | 5 | 33 |
| 04 - Building Skills Iteration 3 | 1 | 7 | 24 |
| 06 - Building UI Prototype skills | 2 | 8 | 19 |
| OrgDocument/orgModel | 5 | 9 | 14 |
| OrgDocument/instructions.md | 1 | 1 | 8 |
| OrgDocument/projects | 0 | 1 | 4 |
| 07 - Building Skills Iteration 5 | 2 | 2 | 2 |

Most mentions are in records of finished work: requirements, task outcomes, test reports and change records in PRJ-01, PRJ-03, PRJ-04, PRJ-06 and PRJ-07, and PRJ-08's analysis. Rewriting them would change the historical record; links in them would break if left alone. T02 decides how they are treated (see Decisions Needed).

Files linking into model folders:

- `OrgDocument/instructions.md` (6)
- `OrgDocument/orgModel/01 - Skill Development Process/main.md` (5)
- `OrgDocument/orgModel/02 - UI Prototype Skill Development Process/main.md` (6)
- `OrgDocument/orgModel/02 - UI Prototype Skill Development Process/test-cases/main.md` (1)
- `OrgDocument/orgModel/03 - Network Diagram Graph Process/main.md` (6)
- `OrgDocument/orgModel/03 - Network Diagram Graph Process/test-cases/main.md` (1)
- `OrgDocument/projects/01 - Building Skills/artifacts/Changes/2026-02-08-SCOPE-CHG-002-add-change-management-skill.md` (1)
- `OrgDocument/projects/01 - Building Skills/artifacts/Changes/2026-02-17-SKILL-CHG-004-add-edps-skill-navigator.md` (1)
- `OrgDocument/projects/01 - Building Skills/main.md` (1)
- `OrgDocument/projects/03 - Building Skills Iteration 2/artifacts/Sample Data/hierarchy-examples.md` (6)
- `OrgDocument/projects/03 - Building Skills Iteration 2/artifacts/Testing/T11-test-cases.md` (1)
- `OrgDocument/projects/03 - Building Skills Iteration 2/artifacts/Testing/T12-test-cases.md` (1)
- `OrgDocument/projects/03 - Building Skills Iteration 2/artifacts/Testing/T7-test-cases.md` (1)
- `OrgDocument/projects/03 - Building Skills Iteration 2/tasks/T12-documentation-automation.md` (1)
- `OrgDocument/projects/03 - Building Skills Iteration 2/tasks/T15-orgmodel-enhancement.md` (10)
- `OrgDocument/projects/04 - Building Skills Iteration 3/artifacts/Testing/edps-compliance-report.md` (1)
- `OrgDocument/projects/06 - Building UI Prototype skills/README.md` (1)
- `OrgDocument/projects/06 - Building UI Prototype skills/main.md` (1)
- `OrgDocument/projects/07 - Building Skills Iteration 5/artifacts/Analysis/implementation-analysis.md` (1)
- `OrgDocument/projects/07 - Building Skills Iteration 5/main.md` (1)
- `OrgDocument/projects/08 - Building Network diagram graph/README.md` (1)
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/01-RecipeWorkflowBoundary/collaboration.md` (1)
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/01-RecipeWorkflowBoundary/domain-model.md` (1)
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/01-RecipeWorkflowBoundary/main.md` (6)
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/01-RecipeWorkflowBoundary/process.md` (1)
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/collaboration.md` (1)
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/domain-model.md` (3)
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/hierarchy-index.md` (8)
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/main.md` (11)
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/pending-orgmodel-updates.md` (6)
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/process.md` (3)
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/test-case-list.md` (1)
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/vocabulary.md` (2)
- `OrgDocument/projects/08 - Building Network diagram graph/main.md` (1)
- `OrgDocument/projects/08 - Building Network diagram graph/tasks/T12-build-entity-properties-and-cross-boundary-highlighting.md` (1)

## 5. R-004: What a Folder Name Carries Today

| Information | Where else it is held | Gap |
|---|---|---|
| Process number | Folder name only, but it stays as the new folder name | None |
| Process name | `root_process.name` in `hierarchy-metadata.json`, `hierarchy-index.json`, `main.md` heading | **G-1**: for a new process the builder derives the name and `root_process.id` from the folder name; after the rename it would get `01` |
| Process id (used by org-model-map ids) | `root_process.id`, kept once written | Covered by G-1 for new processes; existing ids must be kept by the conversion |
| Sub-model number | Folder name only, stays as the new folder name | None |
| Sub-model name | Participant label in the metadata node, `main.md` heading | None for existing trees |
| Which participant a sub-model folder decomposes | `%% Decomposition:` comment (if present), `folder-creation.log` (if present), node `folder` in metadata, and as a last resort the name in the folder name | **G-2**: the PRJ-08 sample writes `%% decomposed: …` (not matched by the builder), has no log, and was matched through the folder name or the stored `folder`. After the rename only a converted metadata `folder` would remain |
| Boundary id for model-validatealignment | `Boundary ID` field in `main.md` if present | **G-3**: without the field the id falls back to the folder name, which repeats (`01`) across levels |
| Reading aid for people browsing | `main.md` heading; `hierarchy-index.md` (per process, written by hierarchy-management navigation) | **G-4**: `main.md` headings are not uniform (`# 01 - Skill Development Process` after an identifier comment; `# RecipeWorkflow Boundary` without a number), and `hierarchy-index.md` exists only in the PRJ-08 sample |
| Paths written into documents | Links, `folder`, `decomposition_link`, `source_diagram`, `hierarchy-index.json`, `linked_orgmodel`, `%% Decomposition` comments | **G-5**: every one must be rewritten in the same step as the rename (T06) |

## 6. Gaps and How T02 Should Close Them

| Gap | Proposed resolution |
|---|---|
| G-1 | The builder takes the process name from the process `main.md` heading (or keeps the stored value), never from the folder name; the id is derived from that name |
| G-2 | Require the `%% Decomposition: <participant> → NN/collaboration.md` comment for every sub-model; the converter writes it where missing (including the sample's `%% decomposed:` form) and the builder drops the name-in-folder fallback |
| G-3 | Require a `Boundary ID` field in a boundary's `main.md`, or make the fallback the boundary's path rather than its folder name |
| G-4 | Fix one `main.md` heading format (`# NN - Name`) for every model folder and generate `hierarchy-index.md` for every process (DD-004); both written by the converter and by the skills that create folders |
| G-5 | The converter rewrites all of these in the same run, previews them first, and checks every link resolves afterwards |

## 7. Name Clashes

- `OrgDocument/orgModel/01 - Skill Development Process 2` (empty, untracked) would have become a second `01`; deleted on 2026-12-11 (DD-009).
- No other clashes: numbers within each folder are unique today.

## 8. Out of Scope

- Project folders (DD-006).
- `.claude/worktrees/nice-lamarr-c00836`: a separate git worktree on another branch (`claude/nice-lamarr-c00836`); it holds its own copy of the skills and is not part of this branch.
- `.claude/skills/*` are symbolic links to `.github/skills` and need no separate change.

## Decisions (2026-12-11)

1. **Records of finished work**: fix links only; wording is left as written (DD-007).
2. **Kebab-case example trees**: converted to index-only names (DD-008).
3. **PRJ-03 T22 fixtures** (`orgmodel-folder`): left as they are; they have no numbered model folders.
4. **Empty folder `01 - Skill Development Process 2`**: deleted (DD-009).

## How This Inventory Was Made

Run from the repository root; repeat after T07 to confirm nothing was missed.

```bash
grep -rnE '[0-9]{2}-[A-Za-z]+Boundary|\[NN\]-\[[A-Za-z ]+\]Boundary|NN-[A-Za-z]+Boundary|\*-\*Boundary|\*Boundary/' .github/skills
grep -rnE '\[NN\] - \[Process|orgModel/[0-9]{2} - |orgModel/\[NN\]|[0-9]{2} - [A-Z][A-Za-z ]+Process' .github/skills
grep -rlE '[a-z]+-boundary/' .github/skills
grep -rnE 'Boundary|folder|orgModel|process_dir' .github/skills/*/scripts/*.py
grep -h '"linked_orgmodel"' OrgDocument/projects/*/project-metadata.json
find OrgDocument -name hierarchy-metadata.json -o -name hierarchy-index.json -o -name collaboration.md
```

Links and mentions in OrgDocument were counted with a script that resolves every relative Markdown link in `.md`, `.json` and `.html` files and keeps those whose target passes through a folder named `NN - …` under `orgModel` or `NN-…Boundary`.
