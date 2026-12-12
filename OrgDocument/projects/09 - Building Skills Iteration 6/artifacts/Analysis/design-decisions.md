# Design Decisions — 09 - Building Skills Iteration 6

**Last Updated**: 2026-12-12

Decisions on the model folder naming fix, taken with the project owner: DD-001 to DD-003 after the first survey below, DD-004 to DD-006 while extracting goals, DD-007 to DD-009 after the T01 inventory, DD-010 at the M1 review, DD-011 after completion (SCOPE-CHG-001). Source: [model-folder-naming-issue.md](../Source%20Materials/model-folder-naming-issue.md).

| ID | Decision | Why | Date |
|---|---|---|---|
| DD-001 | **Sub-model folders are named by their 2-digit index only** (`01`, `02`, …), replacing `[NN]-[Name]Boundary`. Tools recognise a sub-model folder as a name of exactly two digits. The model's name lives in its `main.md` and in `hierarchy-metadata.json`. | A `[NN]-[Name]Boundary` level adds about 25 characters; the 260-character Windows path limit is reached after about 5 levels. Two-digit names add 3 characters per level. | 2026-12-11 |
| DD-002 | **Top-level process folders are also index only** (`OrgDocument/orgModel/01`, …), replacing `[NN] - [Process Name]`. | Uniform naming and the most path budget. People find a process through its `main.md` and the hierarchy index. | 2026-12-11 |
| DD-003 | **Converting trees made with earlier skill versions extends the existing `migration-tools` skill** rather than adding a new skill. | One place for upgrading old document trees; it already has a preview mode that never edits the originals. | 2026-12-11 |
| DD-004 | **Reading aid: both.** Every model folder's `main.md` starts with the model's number and name, and a generated index lists number → name for the whole tree. | The folder name no longer tells a reader which model it holds (R-009). | 2026-12-11 |
| DD-005 | **Depth target: 10 sub-model levels** (a capacity target, not a limit; see DD-010) below a process folder must fit within the 260-character Windows path limit when the repository is cloned to a folder path of up to 100 characters. | Gives R-001 a checkable target. | 2026-12-11 |
| DD-006 | **Project folders are out of scope.** `OrgDocument/projects/NN - Name` keep their names; only model folders change. | They are not model folders, and the issue is about model depth. | 2026-12-11 |
| DD-007 | **Records of finished work: fix links only.** Links into renamed model folders are rewritten so they resolve; the wording of past records (requirements, task outcomes, reports) is left as written. | Keeps the historical record while avoiding broken links (inventory §4, decision 1). | 2026-12-11 |
| DD-008 | **Example trees use index-only names.** The kebab-case example and fixture trees in `model-validatealignment`, `usecase-generatemodel` and `ui-generatemodel` are converted to `01`, `02`, …, with boundary ids taken from the `main.md` field. | Examples should match what the skills produce (inventory §3, decision 2). | 2026-12-11 |
| DD-009 | **The empty untracked folder `orgModel/01 - Skill Development Process 2` was deleted** on 2026-12-11. | It held nothing, was not in git, and would clash with `01` (inventory §7). | 2026-12-11 |
| DD-010 | **Depth is not limited.** The 10-level figure in DD-005 is the capacity the naming must provide, not a limit: no skill rejects, blocks or warns about a hierarchy because of its depth. The only check is the actual path length of each file against the Windows limit (with the clone-folder assumption), and the check reports how many more levels a tree can take. | Owner's review of the convention at M1. | 2026-12-11 |
| DD-011 | **Use-case scripts are named by their use case ID alone:** `use-case-scripts/UC-[###].md`, where `[###]` is a sequence number within one use-case model, from `001` to `999`. The use case's name lives in the script heading and in `use-case-scripts/main.md`. Older `UC-[###]-[slug].md` scripts are renamed by `migration-tools`. Replaces the rule in naming-convention §7 that slugs are cut to fit. | The owner's new PRJ-08 sample tree (commit 4572c7b) failed HN-5: six script paths reached 262–266 characters, all because of the slug. A fixed 9-character name removes the variable part. | 2026-12-12 |

## First Survey (2026-12-11)

- **Folders affected now**: the three process folders in `OrgDocument/orgModel` (they have no sub-model folders yet) and the uploaded test models in PRJ-08 `artifacts/Sample Data/test-orgModel` (one process with one sub-model, `01-RecipeWorkflowBoundary`). Test fixtures in older projects (for example PRJ-03 `T22-fixtures`) hold their own `orgmodel-folder` trees.
- **Longest path today**: 183 characters relative to the repository root (in the PRJ-08 test models), plus the length of the clone's own folder on each machine.
- **Skills that build or read these folder names**: `hierarchy-management` (10 files, including `build_metadata.py`, which recognises sub-model folders by the pattern `NN-NameBoundary`), `hierarchy-validation`, `documentation-automation`, `change-impact-analysis`, `edps-compliance`, `orgmodel-update`, `project-document-management`, `domain-alignentities`, `org-model-map`, `edps-workflow-orchestrator` (a test), and the skills README. `model-validatealignment` uses boundary folder paths as entity scopes, so its examples and fixtures use folder names too.
- **To check during analysis**:
  - `OrgDocument/orgModel` also held an empty folder `01 - Skill Development Process 2`; deleted (DD-009).
  - Whether any ID or link is derived from a folder name (for example the `org-model-map` model ids, `hierarchy-index.json`, relative links in `main.md` files and in project documents that point into `orgModel`).
  - Project folders (`OrgDocument/projects/NN - Name`) are out of scope (DD-006).
