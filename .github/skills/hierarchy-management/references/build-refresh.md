# Build/Refresh Operation (`--op refresh`)

`scripts/build_metadata.py` builds `hierarchy-metadata.json` (schema 1.3) for an orgModel process folder from what is actually in the folder, or refreshes an existing file. It works for processes that were never decomposed, and it is safe to run after any orgModel edit.

```bash
python3 .github/skills/hierarchy-management/scripts/build_metadata.py "OrgDocument/orgModel/01 - Skill Development Process"
python3 .github/skills/hierarchy-management/scripts/build_metadata.py OrgDocument/orgModel/*/            # every process
python3 .github/skills/hierarchy-management/scripts/build_metadata.py --check OrgDocument/orgModel/*/    # exit 1 if any file is missing or stale
python3 .github/skills/hierarchy-management/scripts/build_metadata.py --index OrgDocument/orgModel        # every process, plus the orgModel index
```

`--index ORGMODEL_FOLDER` refreshes every process folder in it, then writes `ORGMODEL_FOLDER/hierarchy-index.json`. The index lists each process (`folder`, `name`, `metadata` path, `schema_version`, `total_nodes`, `last_updated`) and, under `skipped`, any non-empty folder without a `collaboration.md`. Completely empty folders are left out, because git does not track them and listing them would make the index differ between machines. Readers such as the Org Model Map start from this index (G-05). With `--check`, the index is compared too.

Each folder gets one status line: `CREATED`, `UPDATED`, `UNCHANGED`, `MISSING` or `STALE` (with `--check`), `INVALID`, or `SKIP` (no `collaboration.md`), followed by any warnings.

## What it reads

| Source | Gives |
|---|---|
| Every ```` ```mermaid ```` block that starts with `sequenceDiagram` in the process's `collaboration.md` | Level 0 participants, their boxes and messages. Flowcharts and class diagrams are ignored |
| The same in each `[NN]-[Name]Boundary/collaboration.md`, recursively | Participants of each submodel, one level deeper |
| `%% Stereotypes: A=actor \| B=boundary, C=control` comment, the `@{ "type": ..., "label": ... }` form, or the `actor` keyword | Participant `type` |
| `participant Alias as "Label"`, or the `label` in `@{...}` | `label` (the alias when no label is given) |
| `box [colour] [label] ... end` | `box_boundary` and `box_boundaries`. The colour may be `rgb()`/`rgba()`/`hsl()`, `#hex` or a CSS colour name; the label may be quoted. An `end` that closes a `loop`/`alt`/`opt`/`par`/`critical`/`break`/`rect` block does not close the box |
| Message lines (`A->>B: ...` and the other arrow forms) | `complexity_metrics.interaction_count` and `total_interactions_by_level` |

## Rules

1. **Several diagrams in one file form one model.** Participants with the same alias are merged into one node. If their label, type or box differs, the first declaration wins and a warning is printed.
2. **Re-declared participants are not duplicated.** A participant in a child diagram whose alias is already a node in a model above it (the decomposed control shown as an external actor, or a shared actor) is skipped, so each participant appears once, at the highest level where it is declared.
3. **Other id clashes are qualified.** If a child diagram uses an alias that already names a node in another branch, its node key becomes `ParentId.Alias` and a warning is printed.
4. **Linking a boundary folder to its participant.** The builder tries, in order:
   1. `%% Decomposition: <participant> → <folder>/collaboration.md` in the parent diagram, which the decompose operation writes;
   2. the `Decomposed:` line for that folder in `folder-creation.log`;
   3. the node that already had this `folder` in the existing file;
   4. a unique control whose alias, or label in PascalCase, equals the `<Name>` in `[NN]-<Name>Boundary`.

   A folder that matches none of these is reported and left out; nothing is guessed.
5. **Status.** A linked participant becomes `decomposed`, with `folder`, `decomposition_link` and `children` set. Other control participants become `available`, and all other types become `leaf`.
6. **Missing stereotype.** A participant with no stereotype is typed `control`, the documented default, with a warning. A participant labelled `To be defined` (the template placeholder) is skipped.
7. **Fields kept on refresh.** `generated_at`, `root_process.id` and `.name`, `complexity_thresholds`, `performance_baseline`, any other top-level field, `domain_class` on entity nodes, and any node field the builder does not own. Everything else is rebuilt from the orgModel.
8. **Idempotent.** If the rebuilt content equals the file apart from timestamps, the file is not rewritten. Otherwise `last_updated` is set to the current time.
9. **Validated before writing.** The result must pass `metadata_schema.validate`. If it does not, the file is not written and the errors are printed.

## When to run it

- Once per process to create the file (G-02 in PRJ-08's gap analysis).
- After any edit to a `collaboration.md` in the process, or after adding or removing a boundary folder (G-03). `orgmodel-update` and `documentation-automation` should run it after they change a collaboration diagram.
- In CI or before a release, `--check` shows whether any file is out of date.

## Limits

- Sub-folders' scoped copies of `hierarchy-metadata.json` are not written or read; only the process root's file is.
- Types come from the explicit annotations above. The naming-based inference in `diagram-generatecollaboration` is not applied.
- `complexity_metrics.nesting_depth` is 1 when the participant's diagram has any box, and 0 otherwise, because Mermaid does not nest boxes.
