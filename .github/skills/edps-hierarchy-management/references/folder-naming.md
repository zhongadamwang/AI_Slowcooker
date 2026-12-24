# Model Folder Naming

Process folders and sub-model folders are named by their **two-digit number only**. Deep hierarchies then stay within the Windows path limit, because each level adds 3 characters (`\01`) instead of about 26 (`\01-RecipeWorkflowBoundary`). The model's name is kept in its `main.md` heading and in `hierarchy-metadata.json`, and `hierarchy-index.md` lists every model by number and name.

## Names

| Folder | Name | Example |
|---|---|---|
| Process folder (child of the orgModel folder) | `[NN]` | `OrgDocument/orgModel/01` |
| Sub-model folder (child of a process or sub-model folder) | `[NN]` | `OrgDocument/orgModel/01/02/01` |

- `[NN]` runs from `01` to `99` and is unique among its siblings. A new sub-model takes the next unused number; numbers of removed sub-models are not reused.
- No other folder inside a model folder may have a two-digit name. Folders such as `test-cases` or `use-case-scripts` are never read as sub-models.
- **No depth limit.** No skill rejects, blocks or warns about a hierarchy because of its depth. The only limit is each file's actual path length, which `edps-hierarchy-validation` checks (rule HN-5, `scripts/check_path_length.py`): at most 259 characters with a clone folder of up to 100 characters. A file's path inside its own model folder should be at most 80 characters.
- **Use-case scripts** are named by their use case ID alone: `use-case-scripts/UC-[###].md` (for example `UC-001.md`), where `[###]` is a sequence number from `001` to `999` within that model's use-case model (`edps-usecase-generatemodel`). The use case's name is in the script heading. Older `UC-[###]-[slug].md` scripts are renamed with `edps-migration-tools`.

## Where the Name Lives

| Place | Process | Sub-model |
|---|---|---|
| `main.md` first heading (an HTML comment line may come before it) | `# [NN] - [Process Name]` | `# [NN] - [Model Name]`, by default `[Participant Label] Boundary` |
| `hierarchy-metadata.json` | `root_process.name` and `.id` | the decomposed node's `label` |
| `hierarchy-index.md` | in the process folder and the orgModel folder | in the process folder and the orgModel folder |

Tools never take a model's name from a folder name. A new process takes its name from its `main.md` heading; once written, `root_process.name` and `.id` are kept.

## Linking a Sub-Model to Its Participant

The parent's `collaboration.md` declares every sub-model:

```
%% Decomposition: <ParticipantId> → <NN>/collaboration.md
```

`build_metadata.py` also accepts the parent folder's `folder-creation.log` (`CREATED [NN]/` followed by `Decomposed: <ParticipantId>`) and the `folder` already recorded in `hierarchy-metadata.json`. It never matches a folder by its name.

## Boundary IDs

New sub-models get `**Boundary ID**: BND-[path]-[ParticipantId]` in their `## System Boundary` section. `[path]` is the number path from the process root with `/` replaced by `-`, for example `BND-01-02-OrderManagement`. The `**Hierarchy Path**` line holds the number path, for example `01/02`. Existing ids are kept.

## Old Names

Trees made with earlier skill versions use `[NN] - [Process Name]` and `[NN]-[Name]Boundary`. `build_metadata.py` reports such folders as `OLD-NAMING` and writes nothing. Convert the tree with `edps-migration-tools` first: it renames the folders and rewrites every link and metadata path that points into them.
