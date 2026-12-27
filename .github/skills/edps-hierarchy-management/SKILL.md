---
name: edps-hierarchy-management
description: Manage hierarchical process decomposition in EDPS collaboration diagrams. Decomposes control-type participants into Level N+1 sub-processes with their own collaboration diagrams, tracks parent-child relationships across unlimited hierarchy depth, manages the folder structure, and maintains hierarchy metadata, including building or refreshing hierarchy-metadata.json from an existing process folder. Use when a user wants to decompose a participant into a sub-process, move classes to their home after a decomposition, navigate a process hierarchy, roll back a decomposition, view hierarchy statistics, create or refresh hierarchy-metadata.json after orgModel edits, or generate a hierarchy tree visualization.
license: MIT
metadata:
  version: 2.4.0
  last-updated: "2026-12-26"
---

# Hierarchy Management

Decompose control-type participants into sub-process diagrams and manage the full hierarchy tree across EDPS collaboration models.

## Intent

Decompose `control`-type participants into Level N+1 sub-process diagrams, manage the full EDPS hierarchy tree across unlimited decomposition depth, create and maintain folder structures, generate stub documentation files, update parent navigation links, and track hierarchy metadata. Also exposes a `--op migrate` mode that non-destructively upgrades pre-Project 3 flat diagrams to boundary-annotated format (absorbing the `edps-migration-tools` skill).

## Inputs

- **Parent diagram**: `[process-folder]/collaboration.md` — the diagram containing the participant to decompose
- **Target participant**: name of the control-type participant to decompose
- **Optional**: `[process-folder]/hierarchy-metadata.json` — existing hierarchy metadata

## Outputs

- `[parent-folder]/[NN]/collaboration.md` — new Level N+1 diagram, in a sub-model folder named by its two-digit number only
- `[parent-folder]/[NN]/main.md` — sub-process overview headed `# [NN] - [Name]`, with parent/child navigation links and a `## System Boundary` section (see below)
- `[parent-folder]/[NN]/process.md` — activity/workflow diagram for the sub-process
- `[parent-folder]/[NN]/domain-model.md` — class diagram with entities and relationships
- `[process-folder]/hierarchy-metadata.json` and `[process-folder]/hierarchy-index.md` — updated hierarchy metadata and the number-to-name index (created if absent)
- `[parent-folder]/folder-creation.log` — audit log appended with each sub-folder created

**Folder naming.** Process folders (`orgModel/[NN]`) and sub-model folders (`[NN]`) are named by their two-digit number only, so that deep hierarchies stay within the Windows path limit. A model's name lives in the first heading of its `main.md` (`# [NN] - [Name]`) and in `hierarchy-metadata.json`, and `hierarchy-index.md` lists every model by number and name. A folder still named `[NN] - [Name]` or `[NN]-[Name]Boundary` uses the old convention: the scripts report it and do not build it; convert the tree with `edps-migration-tools`. The full rules are in [references/folder-naming.md](references/folder-naming.md).
- Updated navigation links in parent `main.md` and `collaboration.md`

### System Boundary Declaration

Every boundary folder this skill creates corresponds to a [System Boundary Reference](../edps-model-validatealignment/references/cross-model-alignment-contract.md#12-system-boundary-reference) in the shared cross-model alignment contract. This skill is responsible for the **structural** fields of that reference (`boundary_id`, `hierarchy_level`, `hierarchy_path`, `parent_boundary_id`, `corresponds_to_participant`) — all derivable from the decomposition itself and written automatically into the new `main.md`'s `## System Boundary` section.

**`boundary_type` is explicitly NOT auto-populated by this skill.** Per the contract's Section 2.1, `boundary_type` (`software`/`non-software`/`unknown`) must be an explicit, human-confirmed classification — never inferred from the fact that a participant was `control`-type and decomposable (HV-1 eligibility is a diagram-structure concern, orthogonal to real-world software status). This skill writes the `## System Boundary` section with `boundary_type` left as `unknown` and a visible prompt for the user/developer to confirm it, mirroring the existing stub-file discipline (`[TO BE GENERATED - invoke edps-documentation-automation]`) for a different, non-bypassable reason: this field cannot be safely auto-filled by any downstream skill either. `edps-usecase-generatemodel`/`edps-ui-generatemodel` (PRJ-07) will refuse to run against a boundary whose `main.md` still shows `unknown` here — see their own Step 0.

The section's exact text is part of the `main.md` stub in [references/stub-files.md](references/stub-files.md).

This section is additive to the existing stub specification below — it does not replace or change any other stub content, and it is **not** gated behind the `[TO BE GENERATED - invoke edps-documentation-automation]` Content Guard marker, since `boundary_type` confirmation is a decision for the user/developer, not generated content `edps-documentation-automation` can produce from the collaboration diagram.

## Every Control Needs a Disposition

Each `control` participant in every `collaboration.md` has exactly one **disposition**:

| Disposition | Meaning | How it is recorded |
|---|---|---|
| `decomposed` | It has a sub-model | Its sub-model folder and `%% Decomposition: <Id> → [NN]/collaboration.md` |
| `planned` | It will get a sub-model | `%% Disposition: <Id> → planned — <rationale>` |
| `leaf-by-decision` | It stays a leaf, by choice | `%% Disposition: <Id> → leaf-by-decision — <rationale>` |
| `out-of-scope` | It is outside what this model covers | `%% Disposition: <Id> → out-of-scope — <rationale>` |

The comment goes on the line after the control's declaration, next to any `%% Decomposition:` comments. `build_metadata.py` reads it into `hierarchy-metadata.json` (schema 1.4); a control with neither a sub-model nor a comment is "not recorded" and fails `edps-hierarchy-validation`'s HC-1 and the S10 gate.

**Full decomposition is not the target.** A control may stay `leaf-by-decision` at any level. A control can stand for an organization or a system, which is decomposed only to the level that is useful: an ERP system, for example, only to its general functions. Record the decision and its reason rather than decomposing for completeness. Examples are in [references/decomposition-patterns.md](references/decomposition-patterns.md#recording-dispositions); for a model with none recorded yet, the [Backfill Operation](#backfill-operation---op-backfill) proposes them.

## Workflow

### 1. Validate Decomposition Eligibility

Before creating anything:

1. Read the parent `collaboration.md`
2. Identify the target participant's stereotype from the `%% Stereotypes:` comment
3. **If type ≠ `control`** → stop and return:

```json
{
  "error": "control-only-decomposition",
  "participant": "[Name]",
  "type": "[actual-type]",
  "message": "Only control-type participants can be decomposed into sub-processes.",
  "suggestion": "If this participant requires internal detail, consider reclassifying it as 'control', or model its internals as a separate diagram rather than a process decomposition."
}
```

4. Check whether a sub-folder for this participant already exists (decomposition already performed) → warn the user and offer to update instead

### 2. Determine Level and Folder Name

- Detect the current level by inspecting `hierarchy-metadata.json` at the parent level (or counting parent folder depth)
- Assign the next unused two-digit number among the parent's sub-model folders (`01`, `02`, …; numbers of removed sub-models are not reused). A parent holds at most 99 sub-models.
- Folder name: the number only, matching `^\d{2}$`.
- Model name: `[Participant Label] Boundary`, written as the `main.md` heading `# [NN] - [Participant Label] Boundary`.

Example: decomposing `OrderService` (label "Order Service") as the first sub-model of its parent → folder `01/`, heading `# 01 - Order Service Boundary`.

Do not create a folder with a two-digit name inside a model folder for any other purpose; such folders are read as sub-models.

#### 2a. Already Decomposed

Before creating the folder, check whether the participant already has a sub-model: a `%% Decomposition: [ParticipantId] → …` comment in the parent `collaboration.md`, or a node with `status: "decomposed"` in `hierarchy-metadata.json`. If so, the decomposition was already performed: stop and ask the user whether to (a) reuse the existing folder, (b) overwrite its generated files, or (c) cancel.

### 3. Write the Four Stub Files

Create `main.md`, `process.md`, `collaboration.md`, and `domain-model.md` in the new folder, each exactly as given in [references/stub-files.md](references/stub-files.md).

- These are **stubs only**: syntactically valid Markdown and Mermaid with no process content. Do not populate participants, messages, flowchart steps, or classes here. `edps-documentation-automation` generates the content and replaces the stubs.
- Every stub contains the exact marker `[TO BE GENERATED - invoke edps-documentation-automation]`, which is how `edps-documentation-automation` tells a stub from a generated file.
- In `main.md`, fill in the structural fields of the `## System Boundary` section and leave `Boundary Type` as `unknown` with its action-required note, and write the **Browse** line's path to the folder's Model navigation pages ([references/navigation.md §7e](references/navigation.md#7e-links-to-the-model-navigation-pages)).
- Stubs satisfy `edps-hierarchy-validation` rule HN-2 (required files present) as soon as they are written.

### 4. Append the Folder Creation Audit Log

After all files are written, **append** a log entry to `folder-creation.log` in the parent model folder (create if absent). The `CREATED` path is the new folder's number, relative to the folder that holds the log:

```
[ISO-8601 timestamp] CREATED  [NN]/
  Level:      [N+1]
  Parent:     [ParentProcessName] ([parent-folder]/)
  Files:      collaboration.md, main.md, process.md, domain-model.md
  Decomposed: [ParticipantId] (type: control)
  Name:       [Participant Label] Boundary
```

> **Post-Creation Reminder**: After folder creation completes, invoke `edps-documentation-automation` with this folder as the target to generate content-complete documents. The stub files created in Step 3 will be replaced with fully populated `collaboration.md`, `main.md`, `process.md`, and `domain-model.md`. Then run the [Place Classes operation](#place-classes-operation) so the classes the decomposed control used move into the new sub-model instead of staying in both.

### 5. Update Parent Navigation

Add a **Sub-Processes** section (or entry) to:

1. Parent `main.md` — add a link to the new sub-folder's `main.md` (including process and domain-model links), and change the control's row from its disposition to the link. The table lists every control in the diagram ([references/navigation.md](references/navigation.md#7a-parent--child-links-fr-t72)):

```markdown
## Sub-Processes

| Control | Sub-Process | Collaboration | Process Flow | Domain Model |
|---------|-------------|--------------|--------------|-------------|
| `[ParticipantId]` | [[NN] - [Participant Label] Boundary]([NN]/main.md) | [diagram]([NN]/collaboration.md) | [flow]([NN]/process.md) | [model]([NN]/domain-model.md) |
| `[OtherControl]` | planned — [rationale] | | | |
```

2. Parent `collaboration.md` — add a `decomposition` comment after the participant declaration. It is **required**: it is how the scripts know which participant a numbered folder decomposes (the folder name no longer says).

```
%% Decomposition: [ParticipantId] → [NN]/collaboration.md
```

### 6. Update `hierarchy-metadata.json`

Read existing metadata (create if absent) and add an entry for the new sub-process.  
See [references/hierarchy-metadata-schema.md](references/hierarchy-metadata-schema.md) for schema details. Write schema 1.3: also record each new participant's `box_boundary` (its `box ... end` block, or null) and the diagram's `box_boundaries` entry, and set `domain_class` on an entity whose domain-model class has a different name. Check the result with `python3 scripts/metadata_schema.py [process-folder]/hierarchy-metadata.json`.

Key fields to set/update:
- `nodes.[id].status` of the parent participant → `"decomposed"`
- Add a new node entry for the new sub-process
- Update `hierarchy_statistics` (depth, breadth, leaf count, boundary count)
- Run **Process Level Tracking and Scale Management** analysis on the newly created `collaboration.md` and populate `complexity_metrics` for all control-type nodes in the new diagram; recompute `hierarchy_statistics.scale_management`

### 6a. Ask About Sibling Controls

Do not finish silently. List every other control in the parent diagram that has no disposition (no sub-model and no `%% Disposition:` comment), for example:

```
Decomposed OrderService → 02/. Other controls in collaboration.md with no disposition:
  - CartService ("Cart Service")
  - PaymentService ("Payment Service")
For each: decompose now, planned, leaf-by-decision or out-of-scope? (and why)
```

Ask the user to choose one for each, write the `%% Disposition:` comments they give, update the parent `main.md`'s `## Sub-Processes` table (Step 7a), and run `build_metadata.py`. If the user defers a choice, say that the control fails HC-1 until it has one.

### 7. Cross-Reference Navigation Maintenance

After writing the files and updating the parent, make a pass over the navigation links:

- **7a. Parent to child**: the parent `main.md`'s `## Sub-Processes` table lists every control in its diagram: one row per sub-folder, sorted by number, with relative paths and the link text `[NN] - [Name]`, then one row per other control with its disposition and rationale (or "not recorded").
- **7b. Child to parent**: each child `main.md` has a resolving **Parent Process** link, a breadcrumb matching its real folder depth, and the correct level number.
- **7c. Link integrity**: every link in `## Navigation` and `## Sub-Processes` across the tree resolves; report broken links and offer to repair those caused by a rename or move, logging each repair in `folder-creation.log`.
- **7d. After a rollback**: the parent's link row for the removed sub-process is replaced by a disposition row for its control.

The full procedures, the breadcrumb construction rules, rebuilding navigation for an existing tree, the root-level `hierarchy-index.md`, and the hierarchy tree visualization are in [references/navigation.md](references/navigation.md).

## Decomposition Rollback

When the user requests a rollback of a decomposition:

1. Remove the sub-folder and its contents (`collaboration.md`, `main.md`, `process.md`, `domain-model.md`, `hierarchy-metadata.json`) (ask for confirmation first)
2. Revert parent participant's `status` in `hierarchy-metadata.json` to `"available"`
3. Remove the `%% Decomposition:` comment from parent `collaboration.md`
4. Replace the sub-process link row in parent `main.md`'s Sub-Processes table with a disposition row, and ask the user for the control's disposition (it now has none; see Step 6a)
5. Remove the node from `hierarchy-metadata.json`
6. Append a `REMOVED` entry to `folder-creation.log`:
   ```
   [ISO-8601 timestamp] REMOVED  [NN]/
     Reason:   user-requested rollback
     Restored: [ParticipantName] status → available
   ```
7. Report: participant name, folder removed, parent updated

## Process Level Tracking and Scale Management

After every decomposition, and on request, measure each diagram's complexity (participant, message, and control counts against configurable thresholds), raise warnings for diagrams that have grown too large, identify which control participants are decomposition candidates (every undecided control at Level 0 and Level 1; from Level 2 down, those with enough messages), and keep `hierarchy_statistics` (depth, breadth, leaf and boundary counts) current in `hierarchy-metadata.json`.

Thresholds, the metric calculations, warning levels, the candidate-identification rules, and the statistics report are in [references/scale-management.md](references/scale-management.md).

## Multi-Level Deep Decomposition

When decomposing a participant that is already at Level 2 or deeper, apply the same workflow. **There is no maximum depth**: no step rejects, blocks or warns about a hierarchy because of its depth. The only limit is each file's actual path length, which `edps-hierarchy-validation` checks against the Windows limit. Each level's folder nests inside the parent folder:

```
orgModel/01/                       # 01 - Order Process
├── main.md
├── collaboration.md               %% Decomposition: ServiceA → 01/collaboration.md
├── process.md
├── domain-model.md
├── hierarchy-metadata.json
├── hierarchy-index.md
├── folder-creation.log
└── 01/                            # 01 - Service A Boundary
    ├── main.md
    ├── collaboration.md           %% Decomposition: LogicEngine → 01/collaboration.md
    ├── process.md
    ├── domain-model.md
    ├── hierarchy-metadata.json
    └── 01/                        # 01 - Logic Engine Boundary
        ├── main.md
        ├── collaboration.md
        ├── process.md
        ├── domain-model.md
        └── hierarchy-metadata.json
```

Each folder maintains its **own** `hierarchy-metadata.json` scoped to that sub-tree, while the root's metadata covers the full tree.

---

## Build/Refresh Operation (`--op refresh`)

Use this operation to create `hierarchy-metadata.json` for an existing process that has none, including one that was never decomposed, or to bring the file back in line after `collaboration.md` files or boundary folders were edited by hand or by another skill. It rebuilds the file from what is actually in the process folder (sequence-diagram participants, stereotypes, `box ... end` blocks, numbered sub-model folders), keeps manual fields such as `domain_class` and `complexity_thresholds`, and leaves the file untouched when nothing changed. It also writes the process's `hierarchy-index.md`; with `--index`, it writes the orgModel-level `hierarchy-index.json` and `hierarchy-index.md` (every model in every process, by number path and name).

```bash
python3 .github/skills/edps-hierarchy-management/scripts/build_metadata.py "[process-folder]"
python3 .github/skills/edps-hierarchy-management/scripts/build_metadata.py --index OrgDocument/orgModel
python3 .github/skills/edps-hierarchy-management/scripts/build_metadata.py --check --index OrgDocument/orgModel
```

Report every warning it prints to the user. An unmatched sub-model folder or a conflicting participant declaration needs a decision, not a silent fix. An `OLD-NAMING` result means the tree still uses the old folder names; nothing was written, and the tree must be converted with `edps-migration-tools` first. Run it after a decomposition or rollback as well, to confirm the hand-maintained entries match the folders. Rules and limits are in [references/build-refresh.md](references/build-refresh.md).

## Migrate Operation Mode (`--op migrate`)

This operation mode absorbs the functionality of the `edps-migration-tools` skill (retained for backward compatibility). Use `--op migrate` to non-destructively upgrade pre-Project 3 flat (Project 1 style) `collaboration-diagrams.md` / `collaboration-diagrams.json` files to the boundary-annotated (Project 3 style) format.

### Invocation

```
edps-hierarchy-management --op migrate
  [--scope batch|diagram=<diagram-id>]
  [--mode preview|apply]
  [project-folder]/artifacts/Analysis/collaboration-diagrams.md
```

| Flag | Default | Description |
|------|---------|-------------|
| `--scope batch` | `batch` | Migrate all diagrams in the file |
| `--scope diagram=<id>` | — | Migrate a single diagram by ID |
| `--mode preview` | `preview` | Show proposed changes without writing files |
| `--mode apply` | — | Write enhanced counterpart files |

### What it Does

1. **Load** `collaboration-diagrams.md` and/or `collaboration-diagrams.json`.
2. **Classify** each participant using stereotype-classification rules from `edps-diagram-generatecollaboration` (actor / boundary / control / entity heuristics).
3. **Detect** logical boundary groups from message patterns and participant names.
4. **Emit enhanced variants** with box annotations following Project 3 syntax:
   - `box [BoundaryName]` … `end` wrapping
   - `@{ "type": "[stereotype]", "label": "..." }` participant annotations
   - Escape literal semicolons in enhanced Mermaid text as `#59;` per the shared [Mermaid generation rules](../edps-diagram-generatecollaboration/SKILL.md#3-mermaid-generation-rules); preserve message content and order.
5. **Write** output to `*-enhanced.md` / `*-enhanced.json` counterparts (originals **never modified**).
6. **Write** `migration-log.md` summarising per-diagram changes, boundary inferences, and any warnings.

### Non-Destructive Guarantee

Original `collaboration-diagrams.md` and `collaboration-diagrams.json` are **never modified**. All changes are written to the `*-enhanced.*` counterparts.

### After Migration

Once migration is complete, run `edps-diagram-generatecollaboration` boundary validation on the enhanced files, then proceed with `edps-hierarchy-management --op decompose` to start creating Level N+1 sub-processes from the upgraded diagrams.

## Backfill Operation (`--op backfill`)

Use this operation on a process whose controls have no recorded disposition (metadata from before schema 1.4), so that `edps-hierarchy-validation`'s HC-1 and the S10 gate can pass. It has two steps, and the first writes nothing in the orgModel.

```bash
# 1. Preview: print proposals and save them as an editable plan (the plan file is the only thing written)
python3 .github/skills/edps-hierarchy-management/scripts/backfill.py "[process-folder]" [...] --plan backfill-plan.json
# 2. Apply the entries the owner confirmed
python3 .github/skills/edps-hierarchy-management/scripts/backfill.py --apply backfill-plan.json
```

- **Preview.** For every control it proposes `decomposed` when the control has a sub-model folder and `planned` otherwise. For every entity participant, in every diagram, it proposes a `domain_class` matched by the participant id, then by its label without spaces, then case-insensitively, against the classes of that model's `domain-model.md` (entities table and class diagrams). An entity re-declared from a model above is listed but recorded on its node in that model. The output is marked **UNCONFIRMED PROPOSALS**.
- **A proposal is not a decision.** `planned` is only the default. Show the preview to the model's owner; for each control they choose `planned`, `leaf-by-decision` or `out-of-scope` and write a one-line rationale. Full decomposition is not the target.
- **Apply.** Only entries with `"confirmed": true` are written. For a control, a `%% Disposition: <Id> → <value> — <rationale>` comment goes on the line after its declaration in its `collaboration.md` (an existing comment for it is replaced); for an entity, the `domain_class` goes on its node in `hierarchy-metadata.json`. Then the build/refresh operation runs. Every confirmed entry is checked first (a known undecomposed control, a valid value, a rationale; an entity with a node and a class); if any is invalid, nothing is written. Decomposed controls need nothing.
- Preview again after any model change: applying a stale plan is refused for controls that no longer match.

## Place Classes Operation

Puts every business class of a process in its home by the [entity placement](references/entity-placement.md) rule: after a decomposition, after orgModel edits that added or copied classes, or to convert a tree built with the old carry-down rule.

```bash
# 1. Preview: homes, files that would change, and what needs a decision (writes nothing)
python3 .github/skills/edps-hierarchy-management/scripts/place_classes.py "[process-folder]" [--diff]
# 2. Apply once the homes are right
python3 .github/skills/edps-hierarchy-management/scripts/place_classes.py --apply "[process-folder]" \
    [--home Class=folder ...] [--master Class,...] [--accept-suggested]
```

- **Homes** come from `edps-hierarchy-validation`'s placement. A class defined in more than one model, or owned by a decomposed control, has only a *suggested* home (`NEEDS` in the preview); confirm it with `--home Class=folder` (`root` for the process root), or take every suggestion with `--accept-suggested`. Until then `--apply` writes nothing.
- **`--master`** makes classes organization master data: they move to the organization's domain model, `OrgDocument/orgModel/domain-model.md` (created when missing), with `Organization` as owner, and every process draws them by name. Classes the organization's domain model already owns are always treated so. Classes the process root defines are shared with every sub-model: relationships to them stay in the model that uses them.
- **What it writes.** The home keeps the class block, with the attributes and comments of every other copy merged in, and its entities-table row, merged column by column. Equivalent headings are one column (`Definition` and `What it is`; `Requirements`, `References` and `Source`). A cell another copy says more fully (its wording contains the home's) takes that copy's text, and the references of every copy are kept: an id (`R-001`, `FR-2.1`, `SCOPE-ABC-001`, with any number of prefix parts), a range kept whole (`R-010 to R-016`, which also covers the ids inside it), and a project id with the reference it qualifies (`PRJ-01 R-003`); a project id alone is not a reference. In the reference column, a reference that names no project belongs to the project its model's `**Source Requirements**:` lines name. When the merged cell would cite more than one project, each reference is written with its project (the first of a list is enough), and one whose model names no project, or several, is reported as `MANUAL`. When the home's table has no column for references, a `Source` column is added. The home decides the Owner and Defined cells. A wording that cannot be merged, or text under a heading the home's table lacks, keeps the home's text and is reported as `MANUAL`, quoting the other copy, so merge it by hand before or after the apply. Other models draw the class by name only and lose its row. Each relationship is stated once (see the rule), and a model it leaves gets a `(stated in …)` line under Relationships to Other Models. A model showing a sub-domain's class lists it under Exposed from Sub-Domains, or drops it when nothing crosses that sub-domain's boundary. `Carry-Down Exclusions` tables are removed. A class's lifecycle (its `### <Class>` block in the `## Lifecycles` section, see `edps-entity-lifecycle`) and its `Without a lifecycle` row move with it to its home; a Lifecycles section left empty is removed. Actors and other classes outside the rule, comments and blank lines in the diagrams are kept.
- **What it leaves to you** (`MANUAL` in the preview): an entity participant whose class belongs below its model must be moved in the collaboration diagrams, and a row that moved needs an owner from its new model. The model's intro text is not rewritten.
- Afterwards, refresh the metadata and run `check_decomposition_coverage.py`. Running the operation again changes nothing.

## References

- **[Hierarchy Metadata Schema](references/hierarchy-metadata-schema.md)** — JSON schema (v1.3) for `hierarchy-metadata.json`, field definitions, example document, and compatibility rules
- [references/folder-naming.md](references/folder-naming.md) — index-only folder names, where model names live, sub-model links, boundary ids, old names
- [references/build-refresh.md](references/build-refresh.md) — rules of the build/refresh operation
- [scripts/build_metadata.py](scripts/build_metadata.py) — builds or refreshes `hierarchy-metadata.json` from a process folder (tests: `scripts/test_build_metadata.py`)
- [scripts/metadata_schema.py](scripts/metadata_schema.py) — validates a root `hierarchy-metadata.json` against schema 1.2/1.3/1.4 (tests: `scripts/test_metadata_schema.py`)
- [scripts/backfill.py](scripts/backfill.py) — backfill preview and apply for dispositions and domain classes (tests: `scripts/test_backfill.py`)
- [scripts/place_classes.py](scripts/place_classes.py) — place classes in their home by the entity placement rule, preview and apply (tests: `scripts/test_place_classes.py`)
- **[Entity Placement](references/entity-placement.md)** — the self-contained rule: each class has one home, and is shown above it only when a relationship crosses its boundary
- **[Decomposition Patterns](references/decomposition-patterns.md)** — Participant inference heuristics, multi-boundary patterns, and worked examples at each hierarchy level
- [references/stub-files.md](references/stub-files.md) — the four stub file templates
- [references/navigation.md](references/navigation.md) — breadcrumbs, link maintenance, hierarchy index, tree visualization
- [references/scale-management.md](references/scale-management.md) — complexity metrics, thresholds, statistics

## Completion Gate

```bash
python3 .github/skills/edps-workflow-orchestrator/scripts/run_gate.py edps-hierarchy-management \
    --project "OrgDocument/projects/[NN] - [Project Name]" \
    --process "OrgDocument/orgModel/[NN]"
```

The gate needs every control decomposed or with a recorded disposition (HC-1). The sub-model folder, folder file and parent link checks apply only when the metadata's `hierarchy_statistics.decomposed_count` is above zero, so a process whose controls are all `leaf-by-decision`, `out-of-scope` or `planned` passes without a sub-model folder. Build the metadata first: without `hierarchy-metadata.json` those checks cannot be evaluated and the gate is incomplete.
