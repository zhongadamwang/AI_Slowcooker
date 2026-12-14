# Release Notes — Index-Only Model Folders (PRJ-09)

**Branch**: fix-model-hierarchy-naming
**Date**: 2026-12-11

## Summary

Model folders are now named by their two-digit number only: `OrgDocument/orgModel/01/02/`.

- **Where names live:** each model's name is the first heading of its `main.md` (`# 02 - Order Handling Boundary`), and generated `hierarchy-index.md` files list every model by number and name.
- **Why:** deep trees exceeded the Windows 260-character path limit.
- **Path length now:** a tree with 10 sub-model levels needs at most about 230 characters with a 100-character clone folder. No depth limit is enforced.
- **Converting existing trees:** use `migration-tools`. See the [conversion guide](conversion-guide.md).

## Breaking Changes

- **Builder refuses old-named trees.** `hierarchy-management` reports `OLD-NAMING` for a tree with `NN - Name` process folders or `NN-NameBoundary` sub-model folders, and does not build it. Convert it first.
- **Parent → sub-model link.** A sub-model is linked to its parent participant by `%% Decomposition: <Participant> → NN/collaboration.md`, not by its folder name.
- **Renaming a participant no longer renames its folder.** It changes the heading, the link text and the index.
- **Use-case script names (added 2026-12-12, DD-011).** `usecase-generatemodel` names each script by its use case ID alone: `use-case-scripts/UC-001.md`, numbered 001 to 999 within one use-case model. The `usecase-generatemodel` gate and `model-validatealignment` report a `script_ref` that is anything else. `migration-tools` renames older `UC-[###]-[slug].md` scripts and fixes their links and `script_ref` values.
- **Fixture reports are no longer written (added 2026-12-13, DD-012).** `model-validatealignment`'s `run_fixtures.py` only compares results with `expected-report.json`. To keep the generated reports, pass `--out` with a folder outside the skill, usually the project's `artifacts/Testing`. The `generated-report.json/.md` files are gone from `fixtures/`.
- **Boundary id fallback.** When a boundary has no `Boundary ID` field, `model-validatealignment` falls back to its path below the root (`01/02`), not to its folder name.

Project folders keep their `NN - Name` names.

## Changed Skills

| Skill | What changed |
|---|---|
| `hierarchy-management` (2.0.0) | Creates sub-model folders as `NN/`. Puts the name in the `main.md` heading. Writes `%% Decomposition:` comments. Generates `hierarchy-index.md` per process and `hierarchy-index.md/.json` for the orgModel folder. Reports `OLD-NAMING`. New `references/folder-naming.md`; other references, `gate.json` (1.1.0) and tests updated |
| `migration-tools` | New operation **Convert Model Folder Naming** (`scripts/convert_naming.py`):<br>• preview by default; `--apply` renames folders and rewrites links, JSON paths, headings, Hierarchy Path lines, log entries and Decomposition comments<br>• rebuilds metadata and indexes, then checks that links, names and sub-model links survive and that a second run changes nothing<br>New `references/folder-naming-conversion.md`; 9 tests |
| `hierarchy-validation` | New rule HN-5 and `scripts/check_path_length.py`. It checks paths against the Windows limit with a 100-character clone folder, warns about files longer than 80 characters inside a model folder, and reports how many more levels fit. HN-1 is now `^\d{2}$`. HV-1 links a folder to its participant through the Decomposition comment |
| `model-validatealignment` | `alignment_loader.py`:<br>• the id fallback is the path below the root;<br>• a leading `NN - ` in the heading is not part of the boundary name.<br>SKILL.md and alignment contract updated. 5 fixture trees renamed to `01/01/01`. 2 new tests |
| `project-document-management` | Archetype layouts, process and boundary initialization, templates, structure validation and naming conventions use `NN/` folders and `# NN - Name` headings. Duplicate Naming Conventions section merged |
| `documentation-automation` | Reads the level from numbered folders and the name from the `main.md` heading, never from the folder. Keeps the heading and refreshes the index |
| `change-impact-analysis` | CI-1 and CI-3 rewritten:<br>• renaming a participant: MEDIUM (heading, link text, index);<br>• changing an alias breaks the Decomposition link: HIGH.<br>Example paths updated |
| `orgmodel-update` | Paths `OrgDocument/orgModel/[NN]/`; boundary-folder test for its guard; note on where names live |
| `edps-compliance` | EP-4 uses the `%% Decomposition:` form |
| `edps-workflow-orchestrator` | `gate-schema.md` `--process` example; `test_run_gate.py` tests the `[0-9][0-9]/` folder pattern |
| `org-model-map` | `map-data-format.md` examples; the map page test finds processes through `hierarchy-index.json` by name. No code change: ids come from metadata, not folder names |
| `usecase-generatemodel`, `ui-generatemodel` | Worked example trees renamed to `01/01/01`. `ui-generatemodel` links to `orgModel/02` |
| `domain-alignentities` | Scope example `01/01/`; structure described as numbered folders |
| `diagram-generatecollaboration`, `screen-generatelayout`, `screen-generateinventory` | Template paths `orgModel/[NN]/`. `screen-generateinventory` refers to `orgModel/02` |
| Skills `README.md` | orgModel layout and naming paragraph; `migration-tools` catalogue row; `--root` example |

Skills not listed here do not depend on model folder names; they use `{process}`/`{boundary}` placeholders. See the [T01 inventory](../Analysis/inventory.md).

## OrgDocument

- **orgModel:** `01 - Skill Development Process`, `02 - UI Prototype Skill Development Process` and `03 - Network Diagram Graph Process` are now `orgModel/01`, `02` and `03`.
- **PRJ-08 sample:** `Sample Data/test-orgModel` is now `01/01`.
- **Links:** every link and `linked_orgmodel` value into these folders was rewritten. PRJ-08's map pages were rebuilt.
- **Instructions:** `OrgDocument/instructions.md` describes the new naming.
- **Details:** [T07-conversion-report.md](../Testing/T07-conversion-report.md).

## Validation

All seven success criteria pass. Evidence is in [validation-report.md](../Testing/validation-report.md):
- Gates on projects 01–08 give identical results before and after.
- The integration suite passes 101/101.
- The map data is unchanged apart from paths.
- A 10-level tree under a 100-character clone folder has a longest path of 226 characters.

Not covered: a real checkout on Windows.

## Upgrading

1. Merge this branch.
2. Convert other branches and any older document tree with `migration-tools`, following the [conversion guide](conversion-guide.md): preview, then apply.
