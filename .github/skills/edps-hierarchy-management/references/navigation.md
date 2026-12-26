# Cross-Reference Navigation

How navigation links between hierarchy levels are built, verified, and repaired. Step numbers (7a-7d) are the sub-steps of Workflow step 7 in `SKILL.md`.

## Breadcrumb Construction Rules

Build the breadcrumb by walking up the folder hierarchy from the current level to the root. For each ancestor level:

1. Take the ancestor's name from the first heading of its `main.md` (`# [NN] - [Name]`, without the number), or from `hierarchy-metadata.json`. Never derive a name from a folder name: folders are named by number only (see [folder-naming.md](folder-naming.md)).
2. Compute the relative path from the current file to the ancestor's `main.md` by counting the number of `../` steps needed.
3. For the root level (Level 0), always link to `[root]/main.md`.

**Example** — Level 3 model in folder `01/01/02/01` (`# 01 - Validation Engine Boundary`), inside `01/01/02` (Logic Engine Boundary, Level 2), `01/01` (Order Service Boundary, Level 1) and process `01` (Skill Dev Process, Level 0):

```
**Breadcrumb**: [Skill Dev Process](../../../main.md) › [Order Service Boundary](../../main.md) › [Logic Engine Boundary](../main.md) › Validation Engine Boundary
```

(The current level is shown as plain text, not a link.)

## Navigation Maintenance After a Decomposition

After generating all files and updating the parent, perform a cross-reference pass to ensure all navigation links are consistent and intact.

### 7a. Parent → Child Links (FR-T7.2)

Verify and update the **Sub-Processes** section in the parent's `main.md`:

1. Read the parent's `main.md`.
2. Locate (or create) the `## Sub-Processes` section.
3. Ensure the table lists **every control in the parent's `collaboration.md`**: a row with links for each decomposed control (every sub-folder under the parent that contains a `main.md`), and a row with the disposition and rationale for each other control:

```markdown
## Sub-Processes

| Control | Sub-Process | Collaboration | Process Flow | Domain Model |
|---------|-------------|--------------|--------------|-------------|
| `[ParticipantId]` | [[NN] - [Child Name]]([NN]/main.md) | [diagram]([NN]/collaboration.md) | [flow]([NN]/process.md) | [model]([NN]/domain-model.md) |
| `[OtherControl]` | planned — [rationale] | | | |
| `[LeafControl]` | leaf-by-decision — [rationale] | | | |
| `[UndecidedControl]` | not recorded | | | |
```

Rules:
- Decomposed controls come first, sorted by folder number; the other controls follow in diagram order.
- A control's disposition and rationale are copied from its `%% Disposition:` comment; "not recorded" means it has none yet (it fails `edps-hierarchy-validation` HC-1).
- When a control is decomposed, replace its disposition row with the link row; when a decomposition is rolled back, the link row goes back to a disposition row.
- Use **relative paths** (e.g., `01/main.md`), never absolute paths.
- The link text is `[NN] - [Child Name]`, the child's own `main.md` heading, so readers see the name even though the folder is a number.
- Add one row per sub-process sorted by number.
- If a row already exists for a sub-folder (matched by its link target), do not duplicate it.

### 7b. Child → Parent Links (FR-T7.1)

Verify and update the **Navigation** section in each child's `main.md`:

1. Confirm `**Parent Process**: [[ParentProcessName]](../main.md)` is present and the target resolves.
2. Confirm the breadcrumb trail reflects the actual folder depth (count `../` hops required to reach root).
3. Confirm the current level number in `**Level**: [N+1]` matches the folder depth.

If any discrepancy is found, update the child's `main.md` Navigation section in place.

### 7c. Link Integrity Check (FR-T7.4)

After any hierarchy modification (add, remove, or rename a sub-folder), run this check:

1. Walk every `main.md` in the hierarchy tree (all levels).
2. For each `[text](path)` link in `## Navigation` and `## Sub-Processes`:
   - Resolve the relative path from the file's directory.
   - Verify the target file exists.
3. Collect broken links as a list `{ file, link_text, target_path, issue }`.
4. If broken links are found:
   - Report them to the user.
   - Offer to auto-fix relative paths where the target file exists but the path changed (e.g., after a rename or move).
5. If no broken links: confirm "All navigation links verified ✓".

When fixing a broken link caused by a **rename**:
- Detect the new folder number from the filesystem.
- Replace the old number segment in every affected path. (Converting a whole tree from the old `[NN]-[Name]Boundary` names is done by `edps-migration-tools`, not here.)
- Append a `LINK-UPDATE` entry to `folder-creation.log`:
  ```
  [ISO-8601 timestamp] LINK-UPDATE  [affected-file]
    Old link: [old-path]
    New link: [new-path]
    Reason:   [rename | restructure | manual-correction]
  ```

### 7d. Cross-Reference Update on Decomposition Rollback

When rolling back a decomposition (see §Decomposition Rollback), also:

1. Replace the sub-process link row in the parent's `## Sub-Processes` table with a disposition row for its control (`not recorded` until the user chooses one).
2. Remove the breadcrumb reference and Navigation section from the (now deleted) child's `main.md` — this is handled implicitly by folder deletion, but confirm the parent `## Sub-Processes` table has no link to the removed folder and the parent `## Navigation` breadcrumb is unchanged.

### 7e. Links to the Model Navigation Pages

Each model folder's `main.md` links to that level's map and navigator in the Model navigation folder (`edps-model-navigation`), which sits beside the orgModel and mirrors its folders. The line is its own paragraph, right after the key-value lines under the heading:

```markdown
**Browse**: [Map](../../../Model%20navigation/01/05/org-model-map.html) · [Navigator](../../../Model%20navigation/01/05/process-navigator.html)
```

- The path is `../` once for each part of the folder's number path, plus once more (out of the orgModel), then `Model%20navigation/` and the folder's number path. A process folder `01` uses `../../Model%20navigation/01/`.
- The path depends only on where the folder sits, so the line is written once, when the folder is created, and never changes. A rename does not touch it.
- `edps-model-navigation`'s `model_links.py` lists folders whose `main.md` lacks the line, and `--add` adds it.
- The orgModel's `hierarchy-index.md` links to the organization level's two pages the same way.

## Rebuilding Navigation Independently of a Decomposition

Manage the bi-directional navigation links between all levels of the hierarchy. This section provides instructions for generating and maintaining navigation independently of a decomposition event (e.g., after a bulk import or manual folder creation).

### Generate Navigation Links for an Existing Hierarchy

When the user has an existing folder tree without navigation links, rebuild all links in one pass:

1. **Discover** all `main.md` files under the given root folder (recursive).
2. **Build the parent map**: for each `main.md`, the parent is the `main.md` one folder level up. The root has no parent.
3. **Build the children map**: for each `main.md`, children are the `main.md` files in immediate sub-folders.
4. For each `main.md`, write or update:
   - The `## Navigation` section with breadcrumb and **Parent Process** link (skip for root).
   - The `## Sub-Processes` table with one row per child.
5. Run the Link Integrity Check (§7c) after all updates.

### Hierarchy Index at Root Level (FR-T7.3)

Folders are named by number only, so `hierarchy-index.md` is how a reader finds a model by name. `scripts/build_metadata.py` writes it in the **root process folder** on every build or refresh; do not write it by hand. Running the build after any decomposition, rollback or heading change keeps it current, and `--check` reports it when it is stale. Mermaid node labels escape `;` as `#59;` and `"` as `#quot;`, per the shared [Mermaid generation rules](../../edps-diagram-generatecollaboration/SKILL.md#3-mermaid-generation-rules).

```markdown
# Process Hierarchy Index

**Root Process**: 01 - Order Process  
**Metadata Last Updated**: 2026-12-10T00:00:00Z  
**Generated by**: edps-hierarchy-management `build_metadata.py` from [hierarchy-metadata.json](hierarchy-metadata.json); do not edit by hand

Model folders are named by number only. This index gives the name of each one.

## Full Hierarchy Tree

| Level | Model | Collaboration | Process Flow | Domain Model |
|-------|-------|---------------|--------------|--------------|
| 0 | [01 - Order Process](main.md) | [diagram](collaboration.md) | [flow](process.md) | [model](domain-model.md) |
| 1 | [01 - Order Handling Boundary](01/main.md) | [diagram](01/collaboration.md) | [flow](01/process.md) | [model](01/domain-model.md) |
| 2 | [01/01 - Pricing Engine Boundary](01/01/main.md) | [diagram](01/01/collaboration.md) | — | — |

## Hierarchy Tree Diagram

```mermaid
flowchart TD
    M0["01 - Order Process"]
    M1["01 - Order Handling Boundary"]
    M2["01/01 - Pricing Engine Boundary"]
    M0 --> M1
    M1 --> M2
    click M0 "main.md"
    click M1 "01/main.md"
    click M2 "01/01/main.md"
    style M0 fill:#e1f5fe
    style M1 fill:#e8f5e8
    style M2 fill:#fff3e0
```

## Statistics

| Metric | Value |
|--------|-------|
| Model Levels | 3 |
| Models | 3 |
| Participants | 14 |
| Decomposed Participants | 2 |
```

**Generation rules:**
- The process row shows the process folder's number and name; each sub-model row shows its number path from the process root and its name. The name comes from the model's `main.md` heading, or the decomposed participant's label when there is no `main.md` yet.
- A document link is shown only when the file exists (otherwise `—`).
- Rows are in number-path order, which keeps each sub-model under its parent.
- `hierarchy-index.md` is at the root process folder only; it is **not** created inside sub-folders.
- The orgModel-level `hierarchy-index.md`, written by `build_metadata.py --index`, lists every model of every process (number path, level, name) in one table.

## Hierarchy Tree Visualization

When the user requests a tree view, generate a Mermaid `flowchart TD` diagram from `hierarchy-metadata.json`:

```markdown
```mermaid
flowchart TD
    L0["Level 0: [RootName]"]
    L1A["Level 1: [Boundary1]"]
    L1B["Level 1: [Boundary2]"]
    L2A["Level 2: [SubBoundary1]"]
    
    L0 --> L1A
    L0 --> L1B
    L1A --> L2A
    
    style L0 fill:#e1f5fe
    style L1A fill:#e8f5e8
    style L1B fill:#e8f5e8
    style L2A fill:#fff3e0
```
```

Node colors by level:
- Level 0: `#e1f5fe` (light blue)
- Level 1: `#e8f5e8` (light green)
- Level 2: `#fff3e0` (light amber)
- Level 3+: `#f3e5f5` (light lavender)
