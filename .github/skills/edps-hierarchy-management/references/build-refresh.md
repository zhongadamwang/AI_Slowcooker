# Build/Refresh Operation (`--op refresh`)

`scripts/build_metadata.py` builds `hierarchy-metadata.json` (schema 1.3, or 1.5 when dispositions, class owners or exposed classes are recorded) and `hierarchy-index.md` for an orgModel process folder from what is actually in the folder, or refreshes existing files. It works for processes that were never decomposed, and it is safe to run after any orgModel edit. Folder names follow [folder-naming.md](folder-naming.md): process and sub-model folders are named by their two-digit number only.

```bash
python3 .github/skills/edps-hierarchy-management/scripts/build_metadata.py OrgDocument/orgModel/01
python3 .github/skills/edps-hierarchy-management/scripts/build_metadata.py OrgDocument/orgModel/*/            # every process
python3 .github/skills/edps-hierarchy-management/scripts/build_metadata.py --check OrgDocument/orgModel/*/    # exit 1 if any file is missing or stale
python3 .github/skills/edps-hierarchy-management/scripts/build_metadata.py --index OrgDocument/orgModel        # every process, plus the orgModel index
```

`--index ORGMODEL_FOLDER` refreshes every process folder in it, then writes `ORGMODEL_FOLDER/hierarchy-index.json` and `ORGMODEL_FOLDER/hierarchy-index.md`.
- `hierarchy-index.json` (index version 1.1) lists each process (`folder`, `name`, `metadata` path, `schema_version`, `total_nodes`, `last_updated`, and `models`: each sub-model's number `path` from the orgModel folder, `level` and `name`, the name taken from its `main.md` heading or, without one, the participant label) and, under `skipped`, any non-empty folder without a `collaboration.md` or whose name is not two digits. Completely empty folders are left out, because git does not track them and listing them would make the index differ between machines. Readers such as the Org Model Map start from this index and take every model's name from it.
- `hierarchy-index.md` is for people: one row per model in every process, with its number path (`01/02`), level (organisation 0, process 1) and name.

Each process's own `hierarchy-index.md` also has a **Decomposition Dispositions** section: for every model, how many controls are decomposed, planned, leaf by decision, out of scope or have no disposition recorded, with a total row, and under **Pending Sub-Models** each planned control with its rationale.

With `--check`, both index files are compared too.

Each folder gets one status line: `CREATED`, `UPDATED`, `UNCHANGED`, `MISSING` or `STALE` (with `--check`), `INVALID`, `OLD-NAMING`, or `SKIP` (no `collaboration.md`), followed by any warnings or errors.

**Old folder names.** If the process folder is named `[NN] - [Name]`, or any folder in it is named `[NN]-[Name]Boundary`, the result is `OLD-NAMING`: the folders are listed, nothing is written, and the exit code is 1. `--index` likewise writes neither index file while any process folder uses the old name. Convert the tree with `edps-migration-tools` first; building it would lose the sub-models the builder no longer recognises.

## What it reads

| Source | Gives |
|---|---|
| Every ```` ```mermaid ```` block that starts with `sequenceDiagram` in the process's `collaboration.md` | Level 0 participants, their boxes and messages. Flowcharts and class diagrams are ignored |
| The same in each sub-model folder's `collaboration.md` (a direct sub-folder named `^\d{2}$`), recursively | Participants of each submodel, one level deeper. Other folders such as `test-cases` are ignored |
| The process's `main.md` first heading, `# [NN] - [Name]` | `root_process.name` and `.id`, only when the existing file has no name |
| Each sub-model's `main.md` first heading | The model name shown in `hierarchy-index.md` (the participant label when there is no heading) |
| `%% Stereotypes: A=actor \| B=boundary, C=control` comment, the `@{ "type": ..., "label": ... }` form, or the `actor` keyword | Participant `type` |
| `participant Alias as "Label"`, or the `label` in `@{...}` | `label` (the alias when no label is given) |
| `box [colour] [label] ... end` | `box_boundary` and `box_boundaries`. The colour may be `rgb()`/`rgba()`/`hsl()`, `#hex` or a CSS colour name; the label may be quoted. An `end` that closes a `loop`/`alt`/`opt`/`par`/`critical`/`break`/`rect` block does not close the box |
| Message lines (`A->>B: ...` and the other arrow forms) | `complexity_metrics.interaction_count` and `total_interactions_by_level` |
| `%% Disposition: <participant> → planned \| leaf-by-decision \| out-of-scope — <rationale>` comments in a `collaboration.md` (1.4). `->` may replace `→`, and `-` or `--` may replace `—` | The control's `disposition` and `disposition_rationale`, and its status (`planned` → `available`, the others → `leaf`) |
| The entities table of each model's `domain-model.md`: the first table under a heading containing "Entities" or "Business Classes" whose first column is `Class`, when it has an `Owner` column (1.4) | That model's entry in `domain_classes`: each class with its owning participant. Links, code ticks and emphasis are removed; an empty cell or a dash means not recorded |
| An `Exposed from Sub-Domains` table (`Class`, `Home`, `Exposed because`) in a model's `domain-model.md` (1.5) | That model's entry in `domain_exposed`: each class with the folder its Home link points to and the reason |
| `Organization` in the Owner column of any entities table of the process | Reported and recorded as not known (`owner: null`): organization master data is defined in the organization's domain model, `OrgDocument/orgModel/domain-model.md`, which `organization_master_data()` reads |
| A `Carry-Down Exclusions` table, from before the entity placement rule | Nothing: it is reported as no longer used. `place_classes.py` removes it |

## Rules

1. **Several diagrams in one file form one model.** Participants with the same alias are merged into one node. If their label, type or box differs, the first declaration wins and a warning is printed.
2. **Re-declared participants are not duplicated.** A participant in a child diagram whose alias is already a node in a model above it (the decomposed control shown as an external actor, or a shared actor) is skipped, so each participant appears once, at the highest level where it is declared.
3. **Other id clashes are qualified.** If a child diagram uses an alias that already names a node in another branch, its node key becomes `ParentId.Alias` and a warning is printed.
4. **Linking a sub-model folder to its participant.** The builder tries, in order:
   1. `%% Decomposition: <participant> → <NN>/collaboration.md` in the parent diagram, which the decompose operation writes and which every sub-model should have;
   2. the `Decomposed:` line for that folder in the parent folder's `folder-creation.log`;
   3. the node that already had this `folder` in the existing file.

   The folder name is never used to guess the participant. A folder that matches none of these is reported with the comment to add, and left out.
5. **Process name.** `root_process.name` and `.id` are kept once written. For a new file the name comes from the process `main.md` heading; if there is no heading either, the result is `INVALID` and nothing is written. The folder name is never used as a name.
6. **Status.** A linked participant becomes `decomposed`, with `folder`, `decomposition_link` and `children` set. Other control participants become `available`, or `leaf` when their disposition is `leaf-by-decision` or `out-of-scope`, and all other types become `leaf`.
   - **Dispositions (1.4).** A decomposed control needs no `%% Disposition:` comment; its disposition reads as decomposed. A comment on a decomposed control is reported as out of date, and the node gets `disposition: "decomposed"`. A comment with no rationale, an unknown value, or one naming an entity or a participant not in the diagram is reported and ignored.
   - **Disposition only in the metadata.** If the file records a disposition for a control whose diagram has no comment, the builder keeps it, prints a warning with the comment to add, and `--check` reports the file `STALE` until the comment is added. The diagram comment always wins when both exist.
   - **Owners (1.4).** An owner must be a control or entity participant of the same model. Any other value is reported and recorded as `null` (not known), which edps-hierarchy-validation's HE-2 reports.
   - **1.5 only when needed.** The file is written at 1.5, with `hierarchy_statistics.disposition_counts`, only when a disposition, an Owner column or an exposed table is present; otherwise it stays at 1.3.
7. **Missing stereotype.** A participant with no stereotype is typed `control`, the documented default, with a warning. A participant labelled `To be defined` (the template placeholder) is skipped.
8. **No depth limit.** Sub-models are read at any depth; nothing warns about depth.
9. **Fields kept on refresh.** `generated_at`, `root_process.id` and `.name`, `complexity_thresholds`, `performance_baseline`, any other top-level field, `domain_class` on entity nodes, a control's `disposition` and `disposition_rationale` (see rule 6), and any node field the builder does not own. Everything else, including `domain_classes` and `domain_exposed`, is rebuilt from the orgModel; `carry_down_exclusions` is dropped.
10. **Idempotent.** If the rebuilt content equals the file apart from timestamps, and `hierarchy-index.md` is current, nothing is rewritten. Otherwise `last_updated` is set to the current time and the changed files are written.
11. **Validated before writing.** The result must pass `metadata_schema.validate`. If it does not, the file is not written and the errors are printed.

## When to run it

- Once per process to create the file.
- After any edit to a `collaboration.md` or a model `main.md` heading in the process, or after adding or removing a sub-model folder. `edps-orgmodel-update` and `edps-documentation-automation` should run it after they change a collaboration diagram.
- In CI or before a release, `--check` shows whether any file is out of date.

## Limits

- Sub-folders' scoped copies of `hierarchy-metadata.json` are not written or read; only the process root's file is.
- Types come from the explicit annotations above. The naming-based inference in `edps-diagram-generatecollaboration` is not applied.
- `complexity_metrics.nesting_depth` is 1 when the participant's diagram has any box, and 0 otherwise, because Mermaid does not nest boxes.
