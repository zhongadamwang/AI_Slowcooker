# Cross-Model Alignment Contract

**Owning skill**: `edps-model-validatealignment` (new, S39 — see Skill ID Ledger below)
**Consumed by**: `edps-usecase-generatemodel` (new, S32), `edps-ui-generatemodel` (new, S40), `edps-api-generatemodel` (S46), `edps-rules-extract` (S47), `edps-entity-lifecycle`, the six existing `screen-*` skills (S33–S38), `edps-domain-alignentities`, `edps-model-integration`, `edps-orgmodel-update`, `edps-hierarchy-management`, `edps-hierarchy-validation`, `edps-diagram-generatecollaboration`, `edps-workflow-orchestrator`
**Status**: Active — implemented by `scripts/validate_alignment.py`
**Version**: 1.4.0
**Created**: 2026-11-08

## Purpose and Scope

This is the single shared contract referenced by every skill that participates in cross-model alignment across the **UI model**, **use-case model**, **domain model**, and **process model**. It exists so that T02 (`edps-usecase-generatemodel`), T03 (`edps-ui-generatemodel`), and T04 (`edps-model-validatealignment`'s own validator) implement against one agreed schema rather than three incompatible ad-hoc ones.

Version 1.3.0 adds the **API model**: the operations a software boundary offers to the other systems that use it (Sections 2.3 and 3.4). It is checked in the same round as the other models.

Version 1.4.0 adds **rules**: each model's business rules and constraints, stated once in the model they govern, cited by the other models and traced to their sources for tracing only (Sections 3.5 and 3.6).

This document **extends** existing conventions; it does not replace or compete with them:
- It **reuses** `UIModel`/`UIModelEntry`/`Aggregation` exactly as defined in `OrgDocument/orgModel/02/domain-model.md` (02 - UI Prototype Skill Development Process) (D-02). No competing UI schema is introduced here.
- It **reuses** `edps-hierarchy-management`'s hierarchy metadata and folder-decomposition structure, and **delegates** all file/link integrity and cross-level participant-type checks (HV/HX/HN rules) to `edps-hierarchy-validation`, per that skill's own exclusive-ownership statement.
- It **reuses** `edps-diagram-generatecollaboration`'s VR-1–VR-4 boundary-validation rules (participant stereotype classification, boundary-first reception) as the authority on diagram-level boundary correctness. This contract's "system boundary" concept is a **superset concern**: every `boundary`-stereotype participant corresponds to a system boundary in this contract's sense, but not every system boundary identified here need be a decomposed `control`-type participant with its own sub-folder — see Section 2.1 for the precise distinction.
- It **preserves** every screen's singular `ui_model_ref` (never a direct domain-entity reference) and the existing `SCR-[###]`/`UME-[###]`/`LS-[###]`/`IM-[###]`/`IF-[###]`/`DD-[###]`/`FB-[###]` ID formats from `ui-prototyping-conventions.md`.
- It does **not** redefine `edps-documentation-automation` (S11) or renumber `edps-screen-generateinventory` through `edps-screen-discussfeedback` (S33–S38).

## Skill ID Ledger (this task's allocation)

Per the orchestrator's Skill Catalogue (`edps-workflow-orchestrator/SKILL.md`), the full currently-used ID range is S00–S38 with exactly one gap: **S32**. This task allocates:

| Skill | Skill ID | Rationale |
|---|---|---|
| `edps-usecase-generatemodel` | **S32** | Fills the one existing gap in the S00–S38 range rather than extending past S38, where a gap already existed unused |
| `edps-model-validatealignment` | **S39** | New sequential ID, first allocated past the existing S38 ceiling |
| `edps-ui-generatemodel` | **S40** | New sequential ID, second allocated past S38 |

`edps-api-generatemodel` was later allocated **S46**, the next free ID past S45, and `edps-rules-extract` **S47**.

No existing skill ID is renumbered. `edps-documentation-automation` keeps **S11**; `edps-screen-generateinventory` through `edps-screen-discussfeedback` keep **S33–S38** exactly as registered in T10 (PRJ-06). This satisfies the acceptance criterion "new responsibility-based names and unused skill IDs are selected without renumbering S11 or S33-S38."

## 1. Shared Reference Types

All four models (domain, process, use-case, UI) that need to agree on "what entity/boundary are we both talking about" use these shared reference shapes. A reference is a *pointer*, never a duplicate definition — the authoritative definition always lives in exactly one owning document (see Section 1.4).

### 1.1 Scoped Entity Reference

```json
{
  "entity_id": "string",
  "entity_name": "string",
  "scope": "string",
  "defined_in": "string (relative path to the owning domain-model.md or process folder)"
}
```

- **`entity_id`**: the domain entity's existing identifier as it appears in that boundary's `domain-model.md`. Not globally unique across boundaries — see `scope`.
- **`entity_name`**: display name, for human-readable diagnostics only; **never** used to infer identity (per the Implementation Analysis's "never infer *** from display name alone" risk mitigation).
- **`scope`**: the identifying boundary path this entity ID is local to (see 1.2). Two entities with the same `entity_id` but different `scope` are **different entities** — this is how the "scoped entity-name collision" fixture (Acceptance Criterion 2) is resolved: collision is permitted and harmless because identity is `(scope, entity_id)`, not `entity_id` alone.
- **`defined_in`**: resolves to the actual `domain-model.md` (or `process.md`, for process-step-scoped entities) that is the authoritative source. A validator must be able to open this path and confirm the entity actually appears there — a reference that cannot be resolved to its `defined_in` document is a validation failure, not a silent pass (closing the "validator checks only a detached manifest" risk).

**Where a reference may resolve (entity placement).** Each class is defined in one model of its process, its home (`edps-hierarchy-management`'s [entity placement](../../edps-hierarchy-management/references/entity-placement.md)). A reference in a boundary's use-case or UI model therefore resolves:
- in the boundary's own `domain-model.md`, by ID or exact name;
- as a **shared class**: organization master data (a class the organization's domain model, `OrgDocument/orgModel/domain-model.md`, gives the `Organization` as owner), or a class the boundary's process root defines; every boundary of the process may reference these by name;
- as a **qualified reference** `<model folder>:<Class>`, naming a class defined in another model of the same process, with the folder relative to the process root (`root` for the root itself), for example `05/02:UIModelEntry`. It resolves only when that model's `domain-model.md` defines the class.

A reference that resolves none of these ways is `INVALID_INPUT` (Section 4.3).

### 1.2 System Boundary Reference

```json
{
  "boundary_id": "string",
  "boundary_name": "string",
  "boundary_type": "software | non-software | unknown",
  "hierarchy_level": "integer (0 = root)",
  "hierarchy_path": "string (relative path to the boundary's process folder)",
  "parent_boundary_id": "string | null",
  "corresponds_to_participant": "string | null (collaboration.md participant alias, if this boundary is also a decomposed control-type participant)"
}
```

- **`boundary_type`** is the field this entire contract exists to make explicit and non-inferred. Valid values are exactly `software`, `non-software`, or `unknown`. **`unknown` is an explicit, first-class, unresolved classification — never silently treated as `non-software`, and never used to justify creating a UI screen.** This directly implements R-011 and the Implementation Analysis's explicit instruction not to infer software status from folder name, participant stereotype, `control` eligibility, or screen presence.
- **`hierarchy_level`/`hierarchy_path`**: anchors this boundary to its actual position in the process hierarchy tree that `edps-hierarchy-management`/`edps-hierarchy-validation` already maintain. This contract does not introduce a second hierarchy; it annotates the existing one.
- **`corresponds_to_participant`**: **optional, and frequently absent.** This is the field that prevents conflating boundary type with participant stereotype (an explicit requirement from T01's own description — Do not conflate boundary type with participant stereotype). A system boundary in this contract's sense (e.g., "the physical warehouse," "the customer's own home," "a third-party courier company") may have **no** corresponding `control`/`boundary`-stereotype participant in any `collaboration.md` at all — it's a real-world system boundary with actors and use cases, but not a software/decomposition artifact. Conversely, every `control`-type participant that *is* decomposed per HV-1 **does** have a corresponding boundary reference here, with this field populated. **Boundary stereotype (a collaboration-diagram annotation) and this contract's `boundary_type` (software/non-software/unknown) are independent axes** — a `boundary`-stereotype participant inside a diagram says nothing by itself about whether the real-world system boundary it represents is software-typed; that judgment is made explicitly, per Section 2.1.

### 1.3 Actor Reference (relative to a boundary)

```json
{
  "actor_id": "string",
  "actor_name": "string",
  "boundary_id": "string (the boundary this actor interacts with, per Section 1.2)",
  "actor_kind": "human | organization | external-system | internal-role",
  "interaction": "direct | automated"
}
```

`actor_kind` records what the actor is; `interaction` records how it engages the boundary — `direct` when a person performs the steps themselves, `automated` when no person is present (another system, a scheduled trigger). `edps-ui-generatemodel` decides screen-worthiness from `interaction`, because an `internal-role` actor is usually a person.

Actors are always defined **relative to a specific boundary** (per the confirmed decision: "Actors are relative to the boundary under analysis, not restricted to human actors or software-level users"). The same real-world person or organization may be a distinct `Actor Reference` at each boundary level they interact with — this is intentional, not a modeling error, because "actor" here means "role relative to this boundary," not a single global identity record.

### 1.4 Ownership Rule (single source of truth per reference)

| Reference kind | Authoritative owning document | Who may define new ones |
|---|---|---|
| Scoped Entity Reference | that boundary's `domain-model.md` | `edps-domain-extractconcepts`, `edps-domain-alignentities`, `edps-domain-proposenewconcepts` (unchanged) |
| System Boundary Reference | that boundary's `main.md` (new `## System Boundary` section — see Section 5) | `edps-hierarchy-management` (initial creation), this contract's validator (classification only, never creation) |
| Actor Reference | that boundary's `use-case-model.md` (new, Section 3) | `edps-usecase-generatemodel` only |
| UIModelEntry | `ui-model.md`/`.json` (existing, D-02) | `edps-ui-generatemodel` (new) — the existing manual-authoring gap this task closes |
| API operation | `api-model.md`/`.json` (Section 3.4) | `edps-api-generatemodel` only |

No reference is ever *redefined* by a consuming skill — a skill that needs to reference an entity, boundary, or actor includes a **reference** (the shapes above), and a validator resolves that reference back to its one authoritative definition. This is what makes alignment checkable: disagreement means two references pointing at incompatible `defined_in` targets, or a reference that fails to resolve at all, not a vague semantic judgment call.

## 2. Boundary Typing

### 2.1 Explicit Declaration, Never Inferred

Every System Boundary Reference (Section 1.2) must have its `boundary_type` **explicitly declared** at the time the boundary is first identified (typically during `edps-hierarchy-management` decomposition or `edps-usecase-generatemodel`'s own boundary discovery for non-decomposed real-world boundaries). The declaration is recorded in that boundary's `main.md` (Section 5) as a plain, human-readable statement with its rationale — not inferred by any downstream skill from:
- the folder name (folders are named by number only per HN-1, and a folder name was never evidence of software type)
- the `boundary`/`control`/`actor`/`entity` participant stereotype (an orthogonal diagram-annotation axis, per Section 1.2)
- `control`-type decomposition eligibility (HV-1 eligibility is about diagram structure, not real-world software status)
- the presence or absence of a Screen/UIModelEntry (that would be circular: UI applicability is *downstream* of boundary type, per Section 2.2, not evidence for it)

If a boundary's type has not yet been explicitly declared, every skill in this contract's scope must report it as `unknown` and treat that as an **unresolved classification requiring clarification** (Section 4.3) — never as a default of `non-software`, and never as silent permission to proceed with UI generation.

### 2.2 UI Applicability Rule (R-011)

- UI screens (Screens/UIModelEntries, per D-02) may exist **only** within boundaries whose `boundary_type` is explicitly `software`.
- This is **not** a requirement that every `software`-typed boundary have a screen, nor that every use case or process activity within a software boundary have one. `edps-ui-generatemodel` (Section 6) decides screen-worthiness per its own aggregation logic, same as the existing `edps-screen-generateinventory`'s "orphaned entries should be a deliberate, noted decision" convention — this contract only gates *where* UI may exist, not *how much* of it must exist there.
- A boundary with `boundary_type: "non-software"` or `"unknown"` must have **zero** UIModelEntries referencing it. A validator finding a UIModelEntry whose aggregated domain entities trace back to a non-software or unknown-typed boundary reports a hard alignment failure (Section 4), not a warning.

### 2.3 API Applicability Rule

An API model describes what a boundary offers to the other systems that use it. Whether a boundary needs one follows from its use-case actors' `interaction` (Section 1.3), the same field `edps-ui-generatemodel` decides screens by:

| The boundary's use-case actors | UI model | API model |
|---|---|---|
| only `direct` | entries as needed | none |
| only `automated` (other systems, scheduled triggers) | empty, with a `generation_note` | **required** |
| both | entries as needed | **required** |

- Only a `software` boundary may have an API model. One on a `non-software` boundary, or on a software boundary with no `automated` actor, is a hard alignment failure.
- An API the boundary **calls** is not modelled here; it stays a participant in the boundary's `collaboration.md`.
- A software boundary with an `automated` actor and no `api-model.json` is a missing applicable model (Section 4.3), and so is a missing `collaboration.md` for that boundary, since operations are matched against it (Section 3.4).

## 3. Use-Case Model and Script Extensions

This contract defines the **shape** that `edps-usecase-generatemodel` (T02) must produce; T02's own `SKILL.md` defines the generation *process*. Both must conform to this shape.

### 3.1 Use-Case Model (`use-case-model.md`/`.json`)

Stored per-boundary, alongside that boundary's existing `domain-model.md`/`process.md`/`collaboration.md` (not consolidated into one project-wide file — mirroring how `domain-model.md` is already per-boundary in a decomposed hierarchy).

```json
{
  "model_id": "string",
  "boundary_ref": "System Boundary Reference (Section 1.2)",
  "actors": ["Actor Reference (Section 1.3), ..."],
  "use_cases": [
    {
      "use_case_id": "string (UC-[###], scoped per boundary — see 3.3)",
      "name": "string",
      "goal": "string",
      "primary_actor_ref": "string (the actor_id of one entry in this model's actors)",
      "boundary_ref": "string (the boundary_id of the model's own boundary_ref — always the same boundary)",
      "requirement_refs": ["string, ..."],
      "script_ref": "string (relative path to this use case's script file)"
    }
  ],
  "generated_at": "ISO-8601",
  "changelog": [{ "version": "string", "date": "string", "change": "string" }]
}
```

Inside a use-case model, a use case points at its actor and boundary by **ID**, because both are defined in full once at the top of the same file (`actors`, `boundary_ref`). The full reference objects of Section 1 are used where a reference crosses documents.

### 3.2 Use-Case Script (one file per use case, in `use-case-scripts/`)

Each script file is named by its use case ID alone: `use-case-scripts/UC-[###].md` (for example `UC-001.md`), and the use case's `script_ref` is that path. The name lives in the script heading, not the file name (PRJ-09 DD-011).


Per the Implementation Analysis's Use-Case Script Contract, each script records:

```markdown
# Use Case Script — [Name] (UC-[###])

**Actor**: [Actor Reference]
**Goal**: [string]
**System Boundary**: [System Boundary Reference]
**Hierarchy Level**: [integer]
**Requirement References**: [R-xxx, ...]

## Changelog
- v1.0 ([date]): Initial generation

## Trigger
[What starts this use case]

## Preconditions
- [condition, ...] *(Rule: BR-###, only where a rule states it; Section 3.5)*

## Main Flow
1. [Actor/system step, referencing process activities/domain entities where applicable]
2. ...

## Alternative / Exception Paths
*(Omit this section entirely if none apply — do not generate an empty placeholder.)*
- **[Condition]**: [what happens instead, from which main-flow step]

## Postconditions
- [condition, ...]

## UI References
*(Only present if this use case's boundary_type is `software` AND at least one step has an actual Screen/UIModelEntry mapping. Omit entirely otherwise — never a placeholder "N/A" section.)*
- Step [N] → [Screen SCR-xxx / UIModelEntry UME-xxx]
```

### 3.3 Use-Case ID Scoping

`UC-[###]` is a sequence number from `UC-001` to `UC-999` within one use-case model, and is scoped per boundary (same pattern as `UME-[###]`'s per-model scoping, per `ui-prototyping-conventions.md` Section 1) — not globally unique across the whole project. A use case at a parent boundary and one at a child boundary may both be `UC-001`; they are disambiguated by their differing `boundary_ref`, exactly as `UME-[###]` is disambiguated by which model (base/derived) it belongs to.

### 3.4 API Model (`api-model.md`/`.json`)

Stored per boundary, beside its UI model. `api-model.json` is what the validator reads; `api-model.md` is written from it for people, with a `## Changelog` section.

```json
{
  "model_id": "string (APIM-...)",
  "boundary_ref": "string (the boundary_id of the boundary whose folder holds the model)",
  "source_use_case_model": "use-case-model.json",
  "source_domain_model": "domain-model.md",
  "source_collaboration": "collaboration.md",
  "generation_note": "string, only when a decision needs explaining",
  "generated_at": "ISO-8601",
  "changelog": [{ "version": "string", "date": "string", "change": "string" }],
  "operations": [
    {
      "operation_id": "string (OP-[###], scoped per model like UC-[###] and UME-[###]; kept on revision, never reused)",
      "name": "string",
      "caller_refs": ["actor_id of an automated actor in this boundary's use-case model, ..."],
      "message": "string (the text of the collaboration message the operation answers)",
      "use_case_refs": ["use_case_id in this boundary's use-case model, at least one"],
      "reads": ["entity reference, ..."],
      "changes": ["entity reference, ..."],
      "request": [{ "name": "string", "entity_ref": "entity reference", "property": "string, optional" }],
      "response": [{ "name": "string", "type": "string, for data that is not an entity's", "description": "string, optional" }],
      "errors": [{ "code": "string, unique within the operation", "condition": "string" }]
    }
  ]
}
```

- **Entity references** (`reads`, `changes`, a field's `entity_ref`) resolve as a UIModelEntry's `domain_entity_refs` do (Section 1.1). A field has either an `entity_ref` or a `type`; its `property` is free text and is not checked.
- **Matching the collaboration diagram.** The boundary's `collaboration.md` shows outside actors as `actor` participants sending messages to the **entry participant**, the `boundary` participant inside the box that receives them (VR-1, VR-2). A diagram actor is linked to a use-case actor when its label or id equals the actor's `actor_name`, ignoring case and spaces. Every message from a diagram actor linked to an `automated` actor into the entry participant must match exactly one operation's `message`, and every operation's `message` must be such a message from one of its callers. Texts match ignoring case and repeated spaces. Messages from `direct` actors, replies (`-->>`) and messages inside the boundary are not matched.
- **Out of scope**: authentication, versioning, transport details (paths, verbs, status codes), an OpenAPI export and code generation.

The validator reports each of these as an `error` (INVALID_INPUT):

| # | Finding |
|---|---|
| A1 | A software boundary with an `automated` actor has no `api-model.json` |
| A2 | A boundary that needs an API model has no `collaboration.md` |
| A3 | An API model on a non-software boundary, or on a software boundary with no `automated` actor |
| A4 | The model's `boundary_ref` does not name its boundary |
| A5 | A `caller_refs` entry is not an `automated` actor of the boundary's use-case model |
| A6 | A `use_case_refs` entry is not a use case of the boundary, or an operation has none |
| A7 | A `reads`, `changes` or field `entity_ref` does not resolve |
| A8 | A message from an `automated` actor into the entry participant matches no operation |
| A9 | An operation's `message` is not sent by its callers to the entry participant |

An `[UNRESOLVED` marker in any of these references is `clarification-needed`, as for use-case and UI references.

### 3.5 Rules (`rules.md`/`.json`)

Stored per model folder, in any model that has rules: a boundary folder or a process root. `rules.json` is what the checks read; `rules.md` is written from it for people and agents, with a `## Changelog` section. The model's `domain-model.md` keeps its `## Business Rules` heading, with a pointer instead of a list:

```markdown
## Business Rules

This model's rules are in [rules.md](rules.md): BR-022 to BR-026.
```

```json
{
  "model_path": "string (the model folder relative to the orgModel root, e.g. 01/06; 01 for a process root)",
  "generated_at": "ISO-8601",
  "changelog": [{ "version": "string", "date": "string", "change": "string" }],
  "rules": [
    {
      "rule_id": "string (BR-[###], unique across the whole orgModel; kept on revision and when the rule moves; never reused)",
      "title": "string (a short name for the rule's heading)",
      "statement": "string (plain business language; no requirement IDs, project IDs or links)",
      "kind": "business-rule | entity-constraint | external-constraint",
      "strength": "must | should",
      "applies_to": [{ "type": "process | participant | entity | transition | use-case | operation", "ref": "string, absent for process" }],
      "sources": [{ "type": "requirement | document | decision | unknown", "...": "fields by type, see below" }],
      "rationale": "string, optional",
      "status": "active | retired",
      "replaced_by": "BR-[###], optional, for a retired rule"
    }
  ]
}
```

- **Kinds.** `business-rule`: how the process is run (who may do what, approvals, order). `entity-constraint`: an entity's data, identity, values or states. `external-constraint`: a limit set outside the organization (law, regulation, contract, an adopted standard). Project-only constraints (budget, deadline, mandated technology) and design decisions about how a model is built are not rules. A rule is a statement, never executable logic.
- **Strength.** `must` is a rule whose breach is an error in the process; `should` is a recommendation.
- **Home.** A rule lives in the lowest model whose own content it governs, and governs that model and every model below it. A child cites its ancestors' rules; it never copies them. A parent may state its own rule about one of its participants even when a child refines it.
- **Targets.** Each `applies_to` entry resolves in the rule's own model:

  | `type` | `ref` | Resolves when |
  |---|---|---|
  | `process` | none | Always |
  | `participant` | participant id | A participant of the model's `collaboration.md` |
  | `entity` | class name, or `<folder>:<Class>` | As Section 1.1 resolves an entity reference |
  | `transition` | `Class: From --> To` | A transition in the class's lifecycle, in its home `domain-model.md` |
  | `use-case` | `UC-[###]` | A use case of the model's `use-case-model.json` |
  | `operation` | `OP-[###]` | An operation of the model's `api-model.json` |

- **Sources.** At least one per rule. `requirement`: `project`, `requirement`, `document`. `document`: `document` (path from the repository root), `location`. `decision`: `project`, `decision`, `document`. `unknown`: `note`, saying what was searched and where the rule was first written. Any source may add `quote`, at most 300 characters copied exactly, and `requirement` and `decision` sources may add `location`. Sources are trace references (Section 3.6).
- **Retiring.** A rule no longer needed stays in the file with `status: retired` and a changelog entry, so its ID is never reused; `replaced_by` names its successor, if any.

**Citations.** Other models cite a rule by its ID instead of restating it:

| Where | How |
|---|---|
| Use-case script (Section 3.2) | `*(Rule: BR-024)*` at the end of a line in Preconditions, Main Flow, Alternative / Exception Paths or Postconditions; several as `*(Rule: BR-024, BR-026)*` |
| API model error (Section 3.4) | Optional `"rule_ref": "BR-026"` on an error |
| Lifecycle transition | A `**Transition rules**:` line under the lifecycle diagram (`edps-entity-lifecycle`'s format): `Proposed --> Rejected: BR-026`, several separated by ` · ` |

A citation resolves when the rule exists, is `active`, and lives in the citing model or one of its ancestors.

**Checks.** `edps-rules-extract`'s `check_rules.py` runs these on one model folder or the whole orgModel; the alignment round runs them for the boundaries in its scope, and `edps-orgmodel-update` after each write. Errors in a round's scope are `INVALID_INPUT`; warnings are reported by `check_rules.py` and do not change a round's status. `edps-entity-lifecycle`'s `check_lifecycles.py` reports a bad lifecycle citation as LC-9.

| # | Level | Finding |
|---|---|---|
| RL-1 | error | `rules.json` cannot be read, or a rule lacks a field, has an unknown `kind`, `strength`, `status` or target `type`, or an ID not of the form `BR-[###]` |
| RL-2 | error | A rule ID is used twice in the orgModel |
| RL-3 | error | An `applies_to` target does not resolve in the rule's model |
| RL-4 | error | A rule has no source, or a source lacks its type's fields |
| RL-5 | error | A statement contains a requirement ID, a project ID or a link |
| RL-6 | warning | A rule applies to nothing yet |
| RL-7 | warning | The same statement, ignoring case and spaces, is in two models |
| RL-8 | error | A use-case script or API error cites a rule that does not exist, is retired, or is not in the citing model or an ancestor |
| RL-9 | warning | A `domain-model.md` whose `## Business Rules` section lists rules instead of the pointer, or whose pointer names IDs its `rules.json` does not have |
| RL-10 | warning | A link from an orgModel document into a project's `artifacts/` outside a trace place (Section 3.6) |

An `[UNRESOLVED` marker in a rule or a citation is `clarification-needed`.

### 3.6 Trace References and the Context Rule

The orgModel is meant to be enough for an agent to work from. Its references to the sources it was built from are **trace references**: they let someone check where something came from, and the model must make sense without following them. Trace places are:

- a rule's `sources` (Section 3.5);
- a `**Source Requirements**:`, `**Source Analysis**:` or `**See also**:` line, and a `## Requirements Source` section in `main.md`;
- a short label such as a project and decision ID after a statement that already says what it means.

RL-5 keeps project IDs and links out of rule statements, and RL-10 reports links into a project's `artifacts/` from anywhere else. Whether a sentence still makes sense without its reference is for people to judge.

Agents are told this **context rule** wherever they start working with the models (the workflow orchestrator, the navigation skills, and the orgModel's own `README.md`):

> Work from the orgModel: its documents, including each model's `rules.md`, are meant to be enough. Source references (rule sources, Source Requirements lines, Requirements Source sections, links into `OrgDocument/projects/`) are for tracing only. Open a project's source materials or analysis only when the task is to trace something, or the user allows it.

## 4. Alignment Validation and the Modeling Round

### 4.1 Round Definition

A **modeling round** is a bounded creation or revision of the applicable models (domain, process, use-case, and — where applicable — UI) for one identified boundary and any affected parent/child boundaries. A round is **not** a cyclic DAG node; it is a bounded, versioned unit of work layered on top of the existing linear DAG (`edps-usecase-generatemodel` → `edps-ui-generatemodel` → screen pipeline), per the Implementation Analysis's explicit instruction to preserve the existing DAG rather than encode a refinement cycle as one.

### 4.2 Round Report

Every round, on completion, produces an **Alignment Report**, written to that project's `artifacts/Analysis/alignment-report-[round-id].md` (prior rounds' reports are preserved, never overwritten — same convention as `edps-change-management`'s append-only change history).

```json
{
  "round_id": "string",
  "boundary_scope": ["System Boundary Reference, ..."],
  "source_model_versions": {
    "[boundary_id]": {
      "boundary": "content hash of main.md",
      "domain_model": "content hash of domain-model.md, or null if absent",
      "process_model": "content hash of process.md, or null if absent",
      "use_case_model": "content hash of use-case-model.json and its script files, or null if absent",
      "ui_model": "content hash of ui-model.json, or null if absent",
      "api_model": "content hash of api-model.json, or null if absent",
      "collaboration_model": "content hash of collaboration.md, or null if absent",
      "rules_model": "content hash of rules.json, or null if absent"
    }
  },
  "status": "PASS | NEEDS_CLARIFICATION | INVALID_INPUT",
  "findings": [
    {
      "finding_id": "string",
      "severity": "error | clarification-needed",
      "reference_a": "the reference (Section 1) found in one model",
      "reference_b": "the conflicting or unresolved reference found in another model, or null if reference_a simply fails to resolve",
      "description": "string",
      "affected_models": ["domain | process | use-case | ui | api | collaboration | rules, ..."]
    }
  ],
  "clarification_questions": ["string, ... (one per clarification-needed finding; empty otherwise)"],
  "generated_at": "ISO-8601"
}
```

Model versions are content hashes computed by the validator, one set per boundary in scope, so that any later edit to a model is detectable. In `boundary_scope`, `hierarchy_path` is the boundary folder's path as given to the validator (relative to the folder it was run from); the staleness check uses it to find the files again.

Alongside the round reports, the validator maintains `artifacts/Analysis/alignment-status.json`: the latest round's ID, status, scope, and model versions. Round reports are append-only; this pointer is the one file that is overwritten, and it is what a completion gate or the orchestrator reads to learn the current status.

### 4.3 Status Semantics

- **`PASS`**: every entity and system-boundary reference across the applicable model set for this round's scope resolves consistently — same `(scope, entity_id)` pairs mean the same thing everywhere they're referenced, every `boundary_type` in scope is explicitly declared (never `unknown` left unresolved), no UIModelEntry references a non-software or unknown boundary, every API model agrees with its boundary's actors, use cases, entities and collaboration messages (Section 3.4), and every rule and rule citation in scope passes the error checks of Section 3.5.
- **`NEEDS_CLARIFICATION`**: at least one finding exists that is genuinely ambiguous (e.g., an entity-name collision across boundaries without an established scoping relationship, a boundary with `unknown` type that a use case or UI model depends on). The round **cannot** be reported as aligned. Clarification questions are specific and reference the actual conflicting items (same discipline already used by `edps-screen-discussfeedback`'s `[REVIEW NEEDED]` convention and the price-book-test pipeline run's handling of genuinely ambiguous fields — do not invent a plausible-sounding resolution).
- **`INVALID_INPUT`**: a reference fails to resolve to its `defined_in` target at all (e.g., points to a `domain-model.md` that doesn't contain that entity), or a required model is missing entirely for a boundary in scope. This is reported, not silently treated as "not applicable" (per the Implementation Analysis's explicit instruction: "Missing applicable models are reported rather than silently marked not applicable").

### 4.4 Non-Bypassable Alignment Completion

- A round's success (`PASS`) can **only** be set by `edps-model-validatealignment`'s own validator actually running against the current model artifacts. No other skill, gate, or workflow archetype may mark a round as aligned.
- **Solo-mode self-attestation does not apply to this check.** The existing `stakeholder_confirmation` gate-check type's solo/traditional severity resolution (`resolveCheckSeverity()` in `edps-workflow-orchestrator`) is explicitly **not reused here** — model inconsistency is a factual, checkable property of the artifacts themselves, not a stakeholder confirmation of satisfaction. A `rapid` archetype's generally more lenient gate severities, and a solo developer's self-attestation privilege elsewhere in the framework, **cannot convert an inconsistency into a successful alignment report.** This directly implements the Implementation Analysis's risk mitigation: "Keep model inconsistency checks mandatory and distinct from stakeholder-confirmation severity."
- **Revision invalidates prior rounds.** If any model document within a round's `boundary_scope` is edited after that round's report was written, the prior round's `PASS` status is stale for that scope. A `resume` (orchestrator-level or manual) must check `source_model_versions` against the current artifacts before treating a prior round's `PASS` as still valid, by running `validate_alignment.py --check-stale <report.json>`. A stale `PASS` is reported as stale, not silently trusted.
- **Clarification and revalidation.** When a round is `NEEDS_CLARIFICATION`, the workflow is: surface the clarification question(s) → record the human/self-attested (in solo mode, with the same role-play discipline as `edps-requirements-sanitize`/`edps-process-w5h`) answer → update the affected model document(s) → re-run validation → only then may the round transition to `PASS`. A round cannot skip directly from `NEEDS_CLARIFICATION` to `PASS` without an intervening re-validation against updated artifacts.

## 5. File and Folder Layout (Additive to Existing Conventions)

```
[boundary folder, e.g. OrgDocument/orgModel/[NN]/ or a decomposed sub-boundary folder such as OrgDocument/orgModel/[NN]/[NN]/]/
├── main.md                         ← existing; gains a new "## System Boundary" section (Section 1.2 fields, human-readable)
├── domain-model.md                 ← existing, unowned by this contract
├── process.md                      ← existing, unowned by this contract
├── collaboration.md                ← existing, unowned by this contract
├── use-case-model.md               ← NEW (T02), Section 3.1
├── use-case-model.json             ← NEW (T02)
├── use-case-scripts/                ← NEW (T02)
│   ├── main.md                     ← index of scripts in this folder
│   └── UC-001.md                   ← Section 3.2, one file per use case
├── api-model.md                    ← API model for people, written from api-model.json (Section 3.4); only where Section 2.3 requires one
├── api-model.json                  ← API model the validator reads
├── rules.md                        ← the model's rules for people, written from rules.json (Section 3.5); in any model folder that has rules, process roots included
├── rules.json                      ← the model's rules the checks read
├── ui-model.md                     ← existing per D-02 (T03, PRJ-06); NOW machine-generated by edps-ui-generatemodel (T03 of PRJ-07) where boundary_type is software, instead of manually authored
└── ui-model.json                   ← existing per D-02

[project folder]/artifacts/Analysis/
├── alignment-report-[round-id].md/.json  ← NEW, Section 4.2, one per round, never overwritten
└── alignment-status.json                 ← NEW, latest round's status and model versions (overwritten each run)
```

No new project-level artifact category is introduced; `alignment-report-*.md` lives in the existing `Analysis` category (same as `requirements.md`, `domain-concepts.md`, etc. — an analysis output, not source material, not a change record).

## 6. Compatibility Notes for `edps-ui-generatemodel` (T03)

`edps-ui-generatemodel` produces the **same** `UIModel`/`UIModelEntry`/`Aggregation` JSON shape already defined in D-02, with three additive, optional fields that no existing consumer reads: `generation_note` on the model, and `boundary_ref` and `source_use_case_refs` on each entry (defined in `edps-ui-generatemodel`'s `SKILL.md`). No existing field is removed or restructured. Its only new behavior relative to the current manual process is: given a `software`-typed boundary's domain model, use-case model, and process model as inputs, it produces `ui-model.md`/`.json` automatically, closing the orchestrator's previously-documented "S33 uses S06 as an explicitly insufficient proxy prerequisite" gap. `edps-screen-generateinventory` (S33)'s own precondition check continues to apply unchanged: it still verifies a UI Model actually exists and is non-empty before proceeding, regardless of whether that UI Model was produced manually or by `edps-ui-generatemodel`.

A `UIModelEntry`'s `domain_entity_refs` (existing field, D-02) must, under this contract, resolve to entities defined in the domain model of the `software`-typed boundary whose UI model contains the entry. An entry's `boundary_ref`, when present, must name that same boundary, and each `source_use_case_refs` entry must resolve in that boundary's use-case model. `edps-model-validatealignment` is what actually checks this; `edps-ui-generatemodel` is expected to only ever produce compliant entries in the first place, not rely on the validator to catch its own mistakes after the fact.

### 6.1 Compatibility Notes for `edps-api-generatemodel`

The API model is additive. It changes nothing in the use-case, UI, domain or collaboration models, and a boundary that needs no API model (Section 2.3) is checked exactly as before. `edps-api-generatemodel` produces only compliant models; `edps-model-validatealignment` checks them. The two rounds' `source_model_versions` entries for the API model and the collaboration diagram are optional, so a report written before version 1.3.0 still loads.

### 6.2 Compatibility Notes for Rules

Rules are additive. A model with no `rules.json` is checked exactly as before. Citations are optional: an inline `*(Rule: …)*` marker in a use-case script, an optional `rule_ref` on an API error and an optional line under a lifecycle; no existing field changes. The domain model keeps its `## Business Rules` heading, so tools that find sections by it still work. The round report's `rules_model` entry is optional, so a report written before version 1.4.0 still loads.

## 7. Compatibility Notes for the Six Existing Screen Skills (S33–S38)

No schema change to any of `edps-screen-generateinventory`, `edps-screen-generatelayout`, `edps-screen-generatemockup`, `edps-screen-generateflow`, `edps-screen-assembledocument`, or `edps-screen-discussfeedback` is required or proposed by this contract. Their existing gates, ID formats, portability requirements, and file layouts (per `ui-prototyping-conventions.md`) are unchanged. The only new integration point is **upstream**: `edps-ui-generatemodel`'s output is consumed by `edps-screen-generateinventory` exactly as a manually-authored `ui-model.json` would be — the screen pipeline cannot and does not need to distinguish how its input UIModel was produced.

## 8. Fixtures (Positive and Negative) — See `fixtures/`

Per Acceptance Criteria 2–3, this contract ships with worked fixtures validating the rules above, not just prose claims about them:

- `fixtures/three-level-valid/` — a three-level hierarchy (non-software parent boundary → software child boundary → further nested boundary) with a deliberate scoped entity-name collision across two of the levels, demonstrating `PASS` because `(scope, entity_id)` disambiguates the collision correctly.
- `fixtures/unknown-boundary-type/` — a boundary with no declared `boundary_type`, with a use case and a UIModelEntry attempted against it, demonstrating `NEEDS_CLARIFICATION` with a specific clarification question, and demonstrating the UIModelEntry attempt itself is rejected rather than silently created.
- `fixtures/missing-applicable-model/` — a boundary where the use-case model is absent entirely, demonstrating `INVALID_INPUT` (missing model reported, not silently treated as not-applicable).
- `fixtures/manifest-source-disagreement/` — a round report whose manifest claims an entity exists in a `domain-model.md` that does not actually contain it, demonstrating the validator actually opens and checks the referenced document rather than trusting the manifest at face value.
- `fixtures/software-boundary-no-ui-required/` — a `software`-typed boundary with use cases and process activities but deliberately zero UIModelEntries, demonstrating R-011's "software boundaries do not automatically require a screen" is respected, not silently flagged as incomplete. Its only actor is an automated scheduler, so it carries a one-operation API model and the collaboration diagram that operation answers (Section 2.3).

For the API model (Sections 2.3 and 3.4), copies of `edps-api-generatemodel`'s worked example boundary, each with one thing changed:

- `fixtures/api-only-boundary/`: a boundary used only by another system, with an explained empty UI model and an API model matching every incoming message, demonstrating `PASS`.
- `fixtures/api-mixed-boundary/`: the same boundary also used by a person, with a UI entry for the person and operations for the system, demonstrating `PASS`.
- `fixtures/api-missing-model/`: the API model removed, demonstrating `INVALID_INPUT` (A1).
- `fixtures/api-unmatched-message/`: a message with no operation and an operation answering no message, demonstrating `INVALID_INPUT` (A8, A9).
- `fixtures/api-bad-reference/`: an operation citing an unknown use case and another an unknown entity, demonstrating `INVALID_INPUT` (A6, A7).

For rules (Section 3.5), copies of the same worked example with its rules, each with one thing changed:

- `fixtures/rules-valid/`: two rules with sources and resolving targets, cited from a use-case script and API errors, demonstrating `PASS`.
- `fixtures/rules-no-source/`: a rule with no source, demonstrating `INVALID_INPUT` (RL-4).
- `fixtures/rules-unresolved-target/`: a rule applying to an entity its model does not have, demonstrating `INVALID_INPUT` (RL-3).
- `fixtures/rules-missing-cited-rule/`: a use-case script citing a rule no model has, demonstrating `INVALID_INPUT` (RL-8).

Each fixture folder contains the boundary tree for its scenario as real files (`main.md`, `domain-model.md`, and the use-case and UI models the scenario calls for), a `scenario.md` explaining it, and an `expected-report.json`. `scripts/run_fixtures.py` loads each tree from disk, validates it, and compares status and each finding's ID and severity with the expected report.

## 9. Glossary Additions (extends `vocabulary.md`, does not redefine it)

- **System boundary** (this contract's sense): a real-world or architectural boundary around a coherent set of actors and interactions, independent of whether it corresponds to a diagram `boundary`-stereotype participant or a decomposed `control`-type folder. See Section 1.2/2.1.
- **Modeling round**: a bounded, versioned unit of cross-model creation/revision for one or more boundaries, concluding in an Alignment Report. See Section 4.1.
- **Alignment Report**: the structured, round-scoped record of validation findings and status. See Section 4.2.
- **API model**: the operations a software boundary offers to the other systems that use it, each traced to its callers, use cases, entities and the collaboration message it answers. See Sections 2.3 and 3.4.
- **Operation**: one entry of an API model, answering one collaboration message from an automated actor. See Section 3.4.
- **Entry participant**: the `boundary` participant inside a boundary's box that receives the outside actors' messages. See Section 3.4.
- **Rule**: a business rule or constraint, stated once in the model it governs, with its kind, strength, targets and trace-only sources. See Section 3.5.
- **Rule home**: the lowest model whose own content a rule governs; the rule governs that model and every model below it. See Section 3.5.
- **Rule citation**: a reference to a rule by its ID from a use-case script, an API error or a lifecycle transition. See Section 3.5.
- **Trace reference**: a reference to a source the orgModel was built from, kept for tracing only. See Section 3.6.
- **Context rule**: the instruction that agents work from the orgModel and open project sources only for tracing or with the user's leave. See Section 3.6.
- **Use case** (confirmed terminology, per `requirements.md`'s Confirmed Decisions): a named actor–boundary interaction with a goal, documented via a linked script. See Section 3.
