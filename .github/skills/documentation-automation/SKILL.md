---
name: documentation-automation
description: Automate generation of process documentation at each hierarchy level following organizational standards. Auto-generates main.md (with hierarchy navigation and breadcrumb), process.md (level-appropriate activity diagram and description), collaboration.md (EDPS-compliant sequencing with box boundaries and participant stereotypes), and domain-model.md (a class diagram of the boundary's business entities, each with its owning participant, carried down from the decomposed control). Use when a new process folder has been created (e.g., after hierarchy-management decomposition), when existing docs need to be regenerated from collaboration.md, or when a user asks to "document a process", "generate docs", "regenerate documentation", or "fill in the templates" for a hierarchy level.
license: MIT
metadata:
  version: 1.2.0
  last-updated: "2026-12-15"
---

# Documentation Automation

Generate rich, level-appropriate process documentation for every folder in an EDPS process hierarchy.

## Intent

Generate `main.md`, `process.md`, `collaboration.md`, and `domain-model.md` for every EDPS hierarchy node after decomposition events, or when regeneration from source `collaboration.md` is requested. Takes precedence over `orgmodel-update` for these four files in hierarchy-managed folders.

## Scope and Pipeline Position

**Trigger**: Hierarchy decomposition events — invoked after `hierarchy-management` creates a new process folder, or when existing docs need regeneration from `collaboration.md`.

**Primary input**: `[process-folder]/collaboration.md` (participant list, stereotypes, and message flows).

**Operates at**: Each individual EDPS hierarchy node folder (e.g., `orgModel/01/02/`; model folders are named by number only). Generates per-node process documentation.

### Relative to `orgmodel-update`

| Skill | Trigger | Primary Input | Owns |
|-------|---------|---------------|------|
| `documentation-automation` *(this skill)* | Hierarchy decomposition event | `[folder]/collaboration.md` | `main.md`, `process.md`, `collaboration.md`, `domain-model.md` at each EDPS hierarchy node |
| `orgmodel-update` | Project analysis outputs | `domain-alignment.json`, `domain-concepts.json` | `vocabulary.md`, `test-case-list.md` (always); shared files only in non-hierarchy-managed folders |

**Ordering rule**: Within a single process:
- `documentation-automation` always runs **after** `hierarchy-management` decomposition.
- `orgmodel-update` runs from project analysis outputs. If both skills target the same folder, **`documentation-automation` takes precedence** for the four shared files. `orgmodel-update` detects this (a boundary folder, or a decomposition recorded in `hierarchy-metadata.json`) and writes to `pending-orgmodel-updates.md` instead of overwriting.
- `documentation-automation` does **not** generate `vocabulary.md` or `test-case-list.md`; those are owned by `orgmodel-update`.

## Inputs

- **Primary**: `[process-folder]/collaboration.md` — participant list, stereotypes, and message flows
- **Hierarchy context**: `[process-folder]/hierarchy-metadata.json` (if present) or folder-path depth
- **Parent context**: `../collaboration.md` — message exchanges involving the decomposed participant
- **Optional**: `[process-folder]/domain-concepts.json` — for additional entity attributes

## Outputs

Four files written or overwritten in `[process-folder]/`:

| File | Purpose |
|------|---------|
| `main.md` | Business overview, navigation links, decomposition status |
| `process.md` | Level-appropriate activity diagram + step descriptions |
| `collaboration.md` | EDPS-compliant sequence diagram with box syntax and stereotypes |
| `domain-model.md` | Class diagram of this boundary's business entities, an entities table with each class's owner, and any carry-down exclusions |

## Workflow

Apply the shared [Mermaid generation rules](../diagram-generatecollaboration/SKILL.md#3-mermaid-generation-rules) to every Mermaid block written in Steps 4–6, including diagrams annotated in place.

### 1. Determine Hierarchy Level and Process Name

1. If the process root has `hierarchy-metadata.json`: at the root, use `root_process.name` and Level 0; in a boundary folder, find the node whose `folder` is this folder's path and use its `label` as the process name and its `level` + 1 as the level.
2. Otherwise, count the numbered (`[NN]`) folders between the process root and this folder:
   - 0 = Level 0 (the process folder itself)
   - 1 = Level 1, etc.
3. Take the process name from the folder's `main.md` first heading, `# [NN] - [Name]`, without the number (a stub's heading has this form; see `hierarchy-management`'s [stub files](../hierarchy-management/references/stub-files.md)). With no heading, use the decomposed participant's label from the parent's `%% Decomposition:` comment and diagram, plus ` Boundary`. **Never derive a name from a folder name**: folders are named by number only ([folder naming](../hierarchy-management/references/folder-naming.md)).
4. Identify the parent process name the same way from the parent folder's `main.md`, or `[Root Process]` for Level 0.
5. Keep the `# [NN] - [Name]` heading when you replace the `main.md` stub, so the folder stays findable by name. After writing, run `hierarchy-management`'s build (`build_metadata.py [process-folder]`) to refresh `hierarchy-index.md`.

### 2. Extract Participant Inventory from `collaboration.md`

Parse the `sequenceDiagram` block:

1. For each `participant [Alias] as "[Label]"` declaration and the `%% Stereotypes:` comment, record:
   - `alias`, `type` (actor | boundary | control | entity), `label`
   - `box_name`: the `box "[Name]"` block the participant belongs to (empty string if outside all boxes)
2. Build a message list: each `->>`, `-->>`, `-x` arrow becomes `{ from, to, label, async: bool }`.
3. For each participant, calculate `involvement_count` = number of messages where it is sender or receiver.

### 2b. Content Guard Pre-Check

Before writing any of the four files (`main.md`, `process.md`, `collaboration.md`, `domain-model.md`), evaluate each file's current state:

**Stub detection**: A file is classified as a **stub** if it contains the exact substring `[TO BE GENERATED - invoke documentation-automation]` anywhere in its content.

**Non-stub content threshold (FR-T20.5)**: A file is considered to contain non-stub content if it has more than **10 non-placeholder, non-header lines** of substantive text or diagram code. A line is excluded from this count if it:
- Is blank
- Begins with `#` (Markdown heading)
- Contains `[TO BE GENERATED`
- Is a front-matter key/value line (e.g., `**Level**: [N]`)
- Contains only Mermaid comment markers (`%%`) or opening/closing code-block fences

**Decision matrix for each file:**

| File state | Action |
|------------|--------|
| File does not exist | Proceed with generation (no guard) |
| File exists and is a stub (contains `[TO BE GENERATED - invoke documentation-automation]`) | Proceed with generation — replace stub |
| File exists and non-stub line count ≤ 10 | Proceed with generation |
| File exists and non-stub line count > 10 | Prompt user: **"[filename] already contains generated content. Overwrite? (y/N)"** |

If the user responds `y` → overwrite. If the user responds `N` or provides no input → skip that file and preserve its content.

**`--force` flag**: When `documentation-automation` is invoked with `--force`, skip all Content Guard prompts and overwrite all files unconditionally. Use this flag in CI/automated pipelines where interactive prompts are unavailable.

### 3. Generate `main.md`

Use the **Level Content Guide** (§Level Content Guide) to calibrate description depth.
Because `main.md` is also the directory index for this process folder, its Overview must briefly state the folder's purpose and the process content it contains. Its Navigation section must accurately link to the parent, immediate sub-process folders, and core process documents that exist; do not describe unavailable files as present.

```markdown
# [ProcessName] [Boundary|Process]

**Level**: [N]  
**Parent Process**: [[ParentProcessName]](../main.md)  
**Status**: [Active | Decomposed | Draft]  
**Decomposed From**: `[DecomposedParticipantLabel]` (type: control)  <!-- omit for Level 0 -->

## Navigation

**Breadcrumb**: [build from root per the Breadcrumb Construction Rules in hierarchy-management's references/navigation.md]

**Parent Process**: [[ParentProcessName]](../main.md)  <!-- omit for Level 0 -->

**Sub-Processes**: [table per hierarchy-management §5 listing every control in the diagram: a link row for each decomposed control, and its disposition and rationale (or "not recorded") for each other one]

## Overview

[Level-appropriate description — see §Level Content Guide]

## Participant Summary

| Participant | Type | Role |
|-------------|------|------|
| [Label] | [type] | [one-phrase role inferred from message labels] |

## Boundary Rules Applied

| Rule | Status |
|------|--------|
| VR-1: Single External Interface | [✓ Compliant / ⚠ Review] |
| VR-2: Boundary-First Reception | [✓ Compliant / ⚠ Review] |
| VR-3: Control-Only Decomposition | [✓ Compliant / N/A] |

## Decomposition Status

| Control | Disposition | Detail |
|---------|-------------|--------|
| [ControlLabel] | decomposed | [[NN] - [Name]]([NN]/main.md) |
| [ControlLabel] | [planned / leaf-by-decision / out-of-scope / not recorded] | [rationale from its `%% Disposition:` comment] |

## Key Documents

- [Collaboration Diagram](collaboration.md)
- [Process Flow](process.md)
- [Domain Model](domain-model.md)

## Related Changes
<!-- List changes that have impacted this level -->
```

**Boundary rule evaluation:**
- **VR-1 compliant**: only one boundary-type participant exists in the primary box, or there is exactly one actor interacting with the box from outside.
- **VR-2 compliant**: the first message arrow inside the box (from any external participant) targets the boundary-type participant.
- **VR-3 compliant**: only control-type participants are listed in `decomposition_candidates`.

### 4. Generate `process.md`

Use the message sequence in `collaboration.md` to infer activity steps. Map each send-to-boundary → process-call → store interaction triplet to an activity block.

```markdown
<!-- Identifier: P-[NN] -->

# [ProcessName] — Process Flow

**Parent Process**: [[ParentProcessName]](../process.md)  <!-- omit at Level 0 -->
**Hierarchy Level**: [N]

```mermaid
flowchart TD
    [STEPS inferred from collaboration.md — see §Flowchart Inference Rules]
```

## Process Description

### 1. [Step derived from first message group]
[Description]

### 2. [Step derived from second message group]
[Description]

...

## Boundary Rules Applied

- **VR-1** (Single External Interface): All external requests enter through `[BoundaryLabel]`
- **VR-2** (Boundary-First Reception): `[BoundaryLabel]` is the first recipient of every inbound message

## Error Handling

- **Invalid Request**: `[BoundaryLabel]` returns error to caller before engaging control participants
- **Processing Failure**: `[ControlLabel]` rolls back and signals `[BoundaryLabel]` to return failure response
```

#### Flowchart Inference Rules

1. Group consecutive messages by sender/receiver pattern into logical "steps".
2. For each `loop` block in `collaboration.md`, generate a `subgraph` or decision loop in the flowchart.
3. For each `alt` / `else` block, generate a diamond decision node with two branches.
4. The entry node is always the first external actor sending to the boundary.
5. The terminal node is always the boundary returning to the external actor.

### 5. Generate `collaboration.md`

If `collaboration.md` does not yet exist (new sub-folder without a diagram), synthesize one from parent context:

1. Identify the parent participant that was decomposed (the one whose `status` → `decomposed` in parent's `hierarchy-metadata.json`).
2. Apply the Level N+1 collaboration diagram template in [references/collaboration-template.md](references/collaboration-template.md) as the starting point.
3. Apply EDPS validation rules (VR-1, VR-2, VR-3) before writing.

If `collaboration.md` already exists, validate and annotate:

1. Add any participant missing from the diagram's `%% Stereotypes:` comment, inferring its type with the rules in `diagram-generatecollaboration`'s `references/stereotype-classification.md`. Declare participants as `participant [Alias] as "[Label]"`; never use the `@{ "type": ... }` form, which most Mermaid renderers reject.
2. Add `%% BOUNDARY SUMMARY` comment block at the top of each `sequenceDiagram` block if absent:
   ```
   %% [B-N] [BoxName]
   %%         Participants: [alias] ([type]), ...
   %%         Decomposable: [control aliases]
   %%         External actor: [actor alias]
   ```
3. Ensure every `box` block uses the `box rgb(...) "[Name]"` syntax (quoted label) with level-appropriate color:
   - Level 1: `rgb(235, 245, 255)` (light blue)
   - Level 2: `rgb(235, 255, 240)` (light green)
   - Level 3: `rgb(255, 248, 225)` (light amber)
   - Level 4+: `rgb(243, 229, 245)` (light lavender)
4. Keep every `%% Decomposition:` and `%% Disposition:` comment exactly as written; they record each control's disposition (see `hierarchy-management`, Every Control Needs a Disposition). In a new diagram, add no `%% Disposition:` comment yourself: the user chooses dispositions in `hierarchy-management`'s Step 6a.
5. **Individual entities.** Declare one `entity` participant per business class. A participant that stands for several classes (a list, set or aggregate such as "Order Data" for Order, OrderLine and Invoice) is not allowed: split it into one participant per class, each named like its class.
6. Write the annotated file back.

### 6. Generate `domain-model.md`

> **Superseded, 2026-12-23.** The carry-down rule in this step is replaced by the self-contained rule in [entity placement](../hierarchy-management/references/entity-placement.md): move a class into its home model instead of copying it, and show it above its home only in an `Exposed from Sub-Domains` table. Follow that rule wherever this skill still says *carry down* or `Carry-Down Exclusions`; `hierarchy-validation` HE-3 to HE-5 fail copied classes.

```markdown
<!-- Identifier: D-[NN] -->

# [ProcessName] — Domain Model

**Parent Process**: [[ParentProcessName]](../domain-model.md)  <!-- omit at Level 0 -->
**Hierarchy Level**: [N]

## Domain Class Diagram

```mermaid
classDiagram
    [CLASS BLOCKS — one per business class: the entity participants and the classes carried down, styled :::entity]
    [RELATIONSHIP lines between business classes]
```

## Entities

| Class | What it is | Owner |
|-------|------------|-------|
| [ClassName] | [one-line description] | [ParticipantId of the control or entity in this model's collaboration.md whose scope holds it] |

## Carry-Down Exclusions  <!-- omit at Level 0, and when no owned class is left out -->

| Class | Reason |
|-------|--------|
| [ClassName owned by the decomposed control in the parent] | [why this boundary leaves it out, e.g. "Out of scope for this boundary: billing keeps it"] |

## Participant Summary

| Participant | Type | Role |
|-------------|------|------|
| [Label] | [actor|boundary|control|entity] | [inferred from role in messages] |

## Relationships to Parent Domain  <!-- omit at Level 0 -->

- Inherits context from [[ParentProcessName] Domain Model](../domain-model.md)
- `[DecomposedParticipantLabel]` maps to the decomposed participant in the parent diagram
```

**Two different things.** The **Domain Class Diagram** shows business entities and their relationships only. The **Participant Summary** lists the collaboration's participants by role (actor, boundary, control, entity). Do not put actors, boundaries or controls in the class diagram, and do not count one to check the other.

**Class diagram rules:**
- Each `entity` participant in `collaboration.md` resolves to one business class here, by the same name (`class [EntityId]:::entity`). If the class must have another name, set `domain_class` on the participant's node in `hierarchy-metadata.json` instead of renaming either.
- Add every class carried down from the parent (below), even if no participant in this model's diagram touches it yet.
- Apply the [shared class diagram naming conventions](../diagram-generatecollaboration/SKILL.md#naming-conventions-for-class-diagrams) when inferring properties and methods (e.g., "Submit Order" → `OrderId: String`, `SubmitOrder()`) and use the same names in the accompanying model text.
- Infer relationships between business classes from the messages that pass them: a control reading one entity and writing another suggests an association; name it after the business relationship, not the message.

**Ownership (the `Owner` column).** Every class in the entities table has exactly one owner: the control or entity participant of this model's `collaboration.md` whose scope holds the class. When several controls use a class, the owner is the one control whose scope holds it; the others only reference it. An entity participant usually owns its own class. `hierarchy-management`'s `build_metadata.py` reads the column into `domain_classes` (schema 1.4), and `hierarchy-validation` HE-2 reports a class without a valid owner. Ask the user when the owner is not clear from the diagram; do not guess.

**Carry-down when a control is decomposed.** In the new sub-model, read the parent `domain-model.md`'s entities table and take every class whose Owner is the decomposed control:
- Keep each such class **with its name and entity ID unchanged** (the class name, and the entity participant id that stands for it in the child diagram). You may refine its attributes and methods for this level.
- Give it an owner in the child: a control or entity of the child's diagram.
- A class may be left out only with a recorded reason: add a row to the child's `## Carry-Down Exclusions` table (`Class`, `Reason`). `build_metadata.py` records it on the parent control as `carry_down_exclusions`.
- `hierarchy-validation` HE-3 fails a class owned by the decomposed control that is in neither the child's entities nor its exclusions. Classes owned by a `planned` control are pending until its sub-model exists.

### 7. Refresh `hierarchy-metadata.json`

After writing or annotating any `collaboration.md`, run `hierarchy-management`'s build/refresh operation on the process root so the metadata records the participants, stereotypes and boxes just written (PRJ-08 gap G-03):

```bash
python3 .github/skills/hierarchy-management/scripts/build_metadata.py "[process-folder]"
python3 .github/skills/hierarchy-management/scripts/build_metadata.py --index OrgDocument/orgModel
```

`[process-folder]` is the process root (the folder under `OrgDocument/orgModel/`), not the boundary folder. Report any warnings it prints, for example a boundary folder it cannot link to a participant.

---

## Level Content Guide

Calibrate description depth in `main.md`'s **Overview** section by hierarchy level:

| Level | Scope | Overview tone | Process detail |
|-------|-------|---------------|----------------|
| 0 | Whole-organisation | Strategic: business goals, stakeholder groups, value proposition | High-level phases, major decision gates |
| 1 | Functional boundary | Functional: sub-system responsibility, key interfaces | Numbered activity steps with decision points |
| 2 | Sub-system component | Technical: component contract, data flows, error paths | Low-level steps, exception paths, retry logic |
| 3+ | Implementation detail | Implementation: specific algorithms, SLA constraints | Pseudocode-level granularity for steps |

For Level 0, omit "Parent Process" navigation links and the "Decomposed From" header field.

---

## Template Customization

To override the default templates for an organization:

1. Create `[process-folder-root]/doc-templates/` with overrides for any of: `main.md.template`, `process.md.template`, `collaboration.md.template`, `domain-model.md.template`.
2. When documentation-automation runs, check for `doc-templates/[filename].template` walking up to root; if found, use it instead of the built-in template.
3. Placeholders in custom templates follow `{{variable_name}}` syntax (double braces). Supported placeholders mirror the section headings in this file (e.g., `{{ProcessName}}`, `{{Level}}`, `{{ParentProcessName}}`, `{{BreadcrumbTrail}}`, `{{ParticipantSummaryTable}}`).

---

## Integration with Related Skills

| Skill | Relationship |
|-------|-------------|
| `hierarchy-management` | Creates folder structure and hierarchy-metadata.json; documentation-automation populates file content |
| `diagram-generatecollaboration` | Validates EDPS boundary rules used in Step 5; apply its stereotype classification rules when adding annotations |
| `orgmodel-update` | **Downstream / lower precedence for shared files**. Consumes completed per-node docs to update root-level OrgModel analysis. Must be run after `documentation-automation` completes for hierarchy-managed folders. When the folder is hierarchy-managed (a boundary folder, or a decomposition recorded in `hierarchy-metadata.json`), `orgmodel-update` defers to this skill for `main.md`, `process.md`, `collaboration.md`, `domain-model.md` and writes proposed changes to `pending-orgmodel-updates.md` instead. See `orgmodel-update/SKILL.md §Scope and Pipeline Position` for details. |

---

## Validation Checklist

After generating all files, confirm:

- [ ] All four files exist in the target folder
- [ ] `main.md` overview accurately summarizes the folder's purpose and process content
- [ ] `main.md` breadcrumb depth matches actual folder nesting
- [ ] `process.md` flowchart entry/terminal nodes match collaboration.md first/last messages
- [ ] `collaboration.md` every participant has a stereotype listed in the `%% Stereotypes:` comment
- [ ] Every `entity` participant in `collaboration.md` resolves to one class in `domain-model.md`, by the same name or through `domain_class` (`hierarchy-validation` HE-1)
- [ ] Every class in the entities table has an Owner that is a control or entity of this model (HE-2)
- [ ] Every class the parent's decomposed control owns is in this `domain-model.md` with the same name and entity ID, or in its `## Carry-Down Exclusions` table with a reason (HE-3)
- [ ] No entity participant stands for several business classes
- [ ] The class diagram holds business entities only; roles are in the Participant Summary
- [ ] `%% Decomposition:` and `%% Disposition:` comments in `collaboration.md` are unchanged, and `main.md`'s Sub-Processes and Decomposition Status list every control
- [ ] `python3 .github/skills/hierarchy-validation/scripts/check_decomposition_coverage.py --relaxed [process-folder]` reports no HE-1 or HE-3 error
- [ ] Class names, properties, and methods use PascalCase
- [ ] VR-1 and VR-2 status in `main.md` correctly reflects collaboration.md structure
- [ ] Every Mermaid block in `process.md`, `collaboration.md`, and `domain-model.md` parses and renders with the target renderer
- [ ] Literal semicolons in Mermaid labels, messages, and notes are encoded as `#59;`
