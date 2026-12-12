# Index-Only Model Folder Naming Convention (T02)

**Project**: PRJ-09  
**Task**: [T02](../../tasks/T02-specify-the-index-only-naming-convention.md)  
**Date**: 2026-12-11  
**Status**: Approved at M1 (2026-12-11), with DD-010  
**Based on**: [design-decisions.md](design-decisions.md) DD-001 to DD-009, [inventory.md](inventory.md) gaps G-1 to G-5

This is the rule set that the skills (T03, T04, T05) and the converter (T06) implement. It covers model folders only. Project folders (`OrgDocument/projects/NN - Name`) keep their names (DD-006).

## 1. Folder Names

| Folder | Old name | New name | Example path |
|---|---|---|---|
| Process folder (child of `orgModel`) | `[NN] - [Process Name]` | `[NN]` | `OrgDocument/orgModel/01` |
| Sub-model folder (child of a process or sub-model folder) | `[NN]-[Name]Boundary` | `[NN]` | `OrgDocument/orgModel/01/02/01` |

- `[NN]` is two digits, `01` to `99`, unique among the folder's siblings. It is the model's position in its parent and does not change when the model is renamed.
- A new sub-model takes the next unused number in its parent. Numbers are not reused after a sub-model is removed (unchanged from today).
- A parent cannot hold more than 99 sub-models. This was already the limit with the old names.
- Conversion keeps each folder's existing number: `01 - Skill Development Process` becomes `01`, and `01-RecipeWorkflowBoundary` becomes `01`.

## 2. Recognising Model Folders

- **Process folder**: a direct child of the orgModel folder whose name matches `^\d{2}$`.
- **Sub-model folder**: a direct child of a model folder whose name matches `^\d{2}$` and which holds a `collaboration.md`.
- Other folders inside a model folder (such as `test-cases`, `use-case-scripts`, `ui-prototype`) never match `^\d{2}$`, so they cannot be mistaken for sub-models. A skill must not create a folder with a two-digit name inside a model folder for any other purpose.
- **Old names**: a folder named `[NN] - [Name]` or `[NN]-[Name]Boundary` is an old-style model folder. The tools report it with a pointer to the `migration-tools` conversion (§8). They do not build it, and they do not silently skip it.
- **Gate patterns** (`hierarchy-management/gate.json`):
  - folders: `[0-9][0-9]/`;
  - files: `{process}/[0-9][0-9]/…`;
  - `main.md` sub-model link: `\[\d{2} - .+\]\(\d{2}/main\.md\)`.

## 3. Where a Model's Name Lives

The folder name no longer carries the name. The name is held in three places, and the first two are written whenever a model folder is created or converted.

| Place | Process | Sub-model |
|---|---|---|
| `main.md` first heading | `# [NN] - [Process Name]` | `# [NN] - [Model Name]` |
| `hierarchy-metadata.json` | `root_process.name` (and `root_process.id`, derived from the name) | the decomposed node's `label` |
| Generated indexes (§4) | listed | listed |

**Heading rule.**
- The first `#` heading of every model `main.md` is `[NN] - [Name]`, where `[NN]` is the folder's own number.
- An HTML comment line, such as `<!-- Identifier: I-01 -->`, may come before it.
- For a sub-model, `[Name]` is the existing heading text. The converter adds the number in front; for example, `# RecipeWorkflow Boundary` becomes `# 01 - RecipeWorkflow Boundary`. A sub-model created by `hierarchy-management` gets `[Participant Label] Boundary`.

**Name source for tools** (closes **G-1**):
- When `hierarchy-metadata.json` already has `root_process.name` and `root_process.id`, they are kept, as today.
- When it does not, the builder takes the name from the process `main.md` heading after `[NN] - `. It derives the id from that name, as it does today: lower case, non-alphanumerics to `-`.
- When neither exists, the builder stops with an error. It never uses the folder name as a model name.
- The same rule applies to the breadcrumb fallback in `hierarchy-management/references/navigation.md`, which today strips the folder name.

## 4. Generated Indexes (DD-004)

| File | Written by | Lists |
|---|---|---|
| `[process]/hierarchy-index.md` | `build_metadata.py` on every build or refresh | Every model in the process: level, number path, name, and links to its four documents (the existing format in `navigation.md`, with the Process column showing `[number path] - [Name]`) |
| `orgModel/hierarchy-index.md` (new) | `build_metadata.py --index` | The whole tree for every process, one row per model: number path (for example `01/02`), level, name, link to `main.md` |
| `orgModel/hierarchy-index.json` | `build_metadata.py --index` (unchanged) | Each process folder, its name and metadata file |

Example rows of the orgModel-level index:

```markdown
| Path | Level | Model |
|---|---|---|
| [01](01/main.md) | 1 | Skill Development Process |
| [01/01](01/01/main.md) | 2 | Skill Authoring Boundary |
| [02](02/main.md) | 1 | UI Prototype Skill Development Process |
```

Levels in this index follow the Org Model Map (DD-010 in PRJ-08): the organisation is Level 0, processes Level 1. Inside a process's own files, the process stays Level 0, as today.

## 5. Linking a Sub-Model to Its Parent Participant (closes **G-2**)

- Every sub-model is declared in its parent's `collaboration.md` with:
  `%% Decomposition: <ParticipantId> → <NN>/collaboration.md`
- `hierarchy-management` writes this comment when it decomposes. The converter writes it where it is missing; it also replaces other forms such as the sample's `%% decomposed: …`.
- The builder matches a sub-model folder to its participant in this order:
  1. the `%% Decomposition:` comment;
  2. `folder-creation.log`;
  3. the node `folder` in the existing metadata.
- The fallback that reads a participant name out of the folder name is removed. A sub-model folder that none of these sources names is reported, and the report says which comment to add.

## 6. Boundary IDs (closes **G-3**)

- **New boundaries:** `hierarchy-management` writes `**Boundary ID**: \`BND-[path]-[ParticipantId]\`` in the `## System Boundary` section. `[path]` is the hierarchy path with `/` replaced by `-`. Example: `BND-01-RecipeWorkflow`, or `BND-01-02-OrderManagement` for a second-level sub-model. Participant ids are unique within a process tree, so the id is unique within the process.
- **Existing boundaries:** the converter keeps existing ids, because other models refer to them.
- **Hierarchy Path field:** the `**Hierarchy Path**` line becomes the number path, for example `` `01` `` or `` `01/02` ``.
- **Loader fallback:** when `main.md` has no `Boundary ID` field, `model-validatealignment` falls back to the boundary's path relative to the folder it was run on. It no longer uses the folder's own name, which repeats at every level.

## 7. Path-Length Rule (DD-005, closes the R-001 target)

Windows limits a full path to 259 characters (`MAX_PATH` = 260 including the terminating null).

**There is no depth limit** (DD-010). The 10 levels below are the capacity the naming must provide under the stated assumptions, not a maximum. No skill rejects, blocks or warns about a hierarchy because of its depth; the only check is each file's actual path length.

| Part | Characters |
|---|---|
| Clone folder, e.g. `C:\Users\someone\Documents\GitHub\AI_Slowcooker` (assumed maximum) | 100 |
| `\OrgDocument\orgModel\NN` | 24 |
| 10 sub-model levels × `\NN` | 30 |
| `\` before the file's path inside its model folder | 1 |
| **Left for the path inside the deepest model folder** | **104** |

- **Rule**: a file's path inside its own model folder (for example `use-case-scripts/UC-001.md`) must be at most **80 characters**. This leaves 24 characters of margin.
  - The longest such path today is 55 characters (a use-case script in a skill example). In live trees it is 31 (`boundary-validation-report.json`).
  - Use-case scripts are named `UC-[###].md` (DD-011, added 2026-12-12; `[###]` runs from 001 to 999 within one use-case model), so they take 26 characters with their folder. `orgmodel-update`'s `tc-[identifier]-[NNN].md` cuts its slug to stay within the rule.
- **Check** (T05, in `hierarchy-validation`): for every file in a model tree, it computes `100 + len(path from the repository root) + 1`. It reports any result over 259, with the folder to shorten, and reports how many more levels the tree could take as information. It never fails a tree for its depth alone.
- **Trees outside `orgModel`** (for example PRJ-08's `test-orgModel`): the check runs the same way. Their longer prefix lowers their own depth limit, and the check reports that limit.
- **Comparison**: with the old names the process folder costs about 52 characters (`\OrgDocument\orgModel\01 - Skill Development Process`) and each sub-model level about 26 (`\01-RecipeWorkflowBoundary`). With the same 100-character clone folder and the 80-character file rule, only about one sub-model level fits. Even with today's longest live file (31 characters), only about two fit.

## 8. Conversion Rules (for T06 and T07)

The `migration-tools` conversion takes a model tree root (an orgModel folder or a single process folder) and an optional set of other folders whose links should be fixed. It runs in two modes:
- **Preview** lists every change and writes nothing.
- **Apply** makes the changes and then checks them.

1. **Plan the renames**:
   - Every old-style model folder gets its number only.
   - A clash, meaning two siblings with the same number, stops the run with a report.
2. **Rename** the folders, deepest first.
3. **Rewrite paths** that point into renamed folders (closes **G-5**):
   - relative Markdown links in `.md` files;
   - `hierarchy-metadata.json`: `root_process.folder`, node `folder`, `decomposition_link`, `source_diagram`;
   - `hierarchy-index.json`: `folder`, `metadata`;
   - `project-metadata.json`: `linked_orgmodel`;
   - `%% Decomposition:` comments, written in the standard form (§5);
   - `**Hierarchy Path**` lines (§6);
   - links embedded in generated `.html` pages are not rewritten; those pages are rebuilt instead (PRJ-08, in T08).
4. **Link text**:
   - In documents inside model trees, and in `OrgDocument/instructions.md`, link text that is an old folder name becomes `[NN] - [Name]`.
   - In records of finished work, which means every document in project folders, only the link target changes; the wording stays as written (DD-007).
5. **Headings and indexes**:
   - add the number to `main.md` headings (§3);
   - write any missing `%% Decomposition:` comment (§5);
   - regenerate `hierarchy-metadata.json` and both `hierarchy-index` files (§4).
6. **Check after apply**:
   - every relative link that resolved before still resolves;
   - every model name found before (headings, metadata names and labels) is still found;
   - the metadata builder reports no warnings;
   - running apply again changes nothing.
7. **Record**: write a conversion report listing every rename, rewritten path and changed heading.

Out of scope for conversion:
- PRJ-03's `T22-fixtures` trees (`orgmodel-folder`, no numbered model folders);
- `.claude/worktrees/*`;
- project folder names.

Skill example trees in `model-validatealignment`, `usecase-generatemodel` and `ui-generatemodel` are converted by hand in T04 (DD-008). They use kebab-case names, not the old EDPS pattern, so the converter does not recognise them.

## 9. Schema and Format Changes

| Artifact | Change | Version |
|---|---|---|
| `hierarchy-metadata.json` | None to fields; path values become number paths (`"folder": "01/02"`) | Stays **1.3**. Field meanings are unchanged, and a 1.3 file with old paths is still valid until converted |
| `hierarchy-index.json` | None | Stays 1.0 |
| `hierarchy-index.md` | Process column shows `[number path] - [Name]`; now written on every build | Format note in `navigation.md` |
| `orgModel/hierarchy-index.md` | New file (§4) | — |
| Org Model Map data | None; ids come from metadata, not folder names. Source paths on the page change after rebuilding | Stays 2.0 |

## 10. How Each Inventory Gap Is Closed

| Gap | Closed by | Implemented in |
|---|---|---|
| G-1 Process name and id taken from the folder name | §3 name source rule | T03 |
| G-2 Sub-model matched to its participant through the folder name | §5 required `%% Decomposition:` comment; fallback removed | T03, T06 |
| G-3 Boundary id falls back to the folder name | §6 id format and path fallback | T03 (stub), T04 (loader) |
| G-4 `main.md` headings not uniform; `hierarchy-index.md` only in one tree | §3 heading rule, §4 indexes | T03, T06 |
| G-5 Paths written into documents | §8 step 3 | T06 |

## 11. Examples

Illustrative, using the PRJ-08 sample process as if it were in `orgModel`. Before:

```
OrgDocument/orgModel/
├── hierarchy-index.json
└── 01 - eService Express Operations/
    ├── main.md                          # 01 - eService Express Operations
    ├── collaboration.md                 %% decomposed: RecipeWorkflow → 01-RecipeWorkflowBoundary/collaboration.md
    ├── hierarchy-metadata.json          "folder": "01-RecipeWorkflowBoundary"
    └── 01-RecipeWorkflowBoundary/
        └── main.md                      # RecipeWorkflow Boundary
```

After:

```
OrgDocument/orgModel/
├── hierarchy-index.json                 "folder": "01"
├── hierarchy-index.md                   | [01/01](01/01/main.md) | 2 | RecipeWorkflow Boundary |
└── 01/
    ├── main.md                          # 01 - eService Express Operations
    ├── collaboration.md                 %% Decomposition: RecipeWorkflow → 01/collaboration.md
    ├── hierarchy-metadata.json          "folder": "01", root_process.name "eService Express Operations"
    ├── hierarchy-index.md
    └── 01/
        └── main.md                      # 01 - RecipeWorkflow Boundary
```
