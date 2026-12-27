# API Model — Design

**Project**: PRJ-15 Add API model
**Task**: T01
**Date**: 2026-12-26
**Status**: Approved by the owner 2026-12-26, with D-1 to D-3 as recommended
**Sources**: [requirements](../Analysis/requirements.md) R-001 to R-020, [open-question answers](../Source%20Materials/open-question-answers.md)

## 1. What it is

A boundary's **API model** lists the operations the boundary offers to the other systems that use it. It plays the role for those systems that the UI model plays for people. Each operation says:
- who calls it;
- which collaboration message it answers;
- which use case it serves;
- which entities it reads and changes;
- what data goes in and out, and which errors can come back.

It sits beside the other models in the boundary folder:

```
[boundary folder]/
├── main.md, domain-model.md, process.md, collaboration.md   ← unchanged
├── use-case-model.md / .json, use-case-scripts/              ← unchanged
├── ui-model.md / .json                                       ← unchanged; empty with a note when no person uses the boundary
└── api-model.md / .json                                      ← NEW: when another system uses the boundary
```

## 2. Which boundaries need one

The rule follows the use-case actors, as the UI model's rule does:

| The boundary's use-case actors | UI model | API model |
|---|---|---|
| only `interaction: direct` (people) | entries as needed | **none** |
| only `interaction: automated` (other systems, scheduled triggers) | empty, with a `generation_note` (as today) | **required** |
| both | entries as needed | **required** |

- Only a `software` boundary can have an API model. `non-software` and `unknown` boundaries keep their present rules, and an API model on one of them is an error.
- An API the boundary **calls**, such as the GitHub REST API in this organization's 01/01, stays a participant in the boundary's collaboration diagram. It gets no API model (R-015).
- **Decision D-1, for the owner:** the rule uses `interaction`, not `actor_kind`, so a scheduled trigger counts as a caller. Its operation is whatever the trigger starts, for example "Start the reconciliation". This is the same field the UI skill uses to decide on screens, so the two rules mirror each other. The consequence is that the existing alignment fixture `software-boundary-no-ui-required`, whose only actor is an automated "Nightly Scheduler", would need an API model and a collaboration diagram to keep passing (T06).

## 3. api-model.json

```json
{
  "model_id": "APIM-STATUS-API",
  "boundary_ref": "BND-STATUS-API",
  "source_use_case_model": "use-case-model.json",
  "source_domain_model": "domain-model.md",
  "source_collaboration": "collaboration.md",
  "generation_note": "string — only when a decision needs explaining",
  "generated_at": "ISO-8601",
  "changelog": [{ "version": "1.0", "date": "2026-12-26", "change": "Initial generation from use-case-model.json (UCM-STATUS-API)" }],
  "operations": [
    {
      "operation_id": "OP-001",
      "name": "Report a service request",
      "caller_refs": ["A-001"],
      "message": "Report a service request",
      "use_case_refs": ["UC-001"],
      "reads": ["E-031"],
      "changes": ["E-030"],
      "request": [
        { "name": "customerId", "entity_ref": "E-031" },
        { "name": "description", "entity_ref": "E-030", "property": "description" },
        { "name": "externalReference", "type": "string", "description": "The CRM's own case number" }
      ],
      "response": [
        { "name": "requestId", "entity_ref": "E-030", "property": "requestId" }
      ],
      "errors": [
        { "code": "UNKNOWN_CUSTOMER", "condition": "No Customer with that id" }
      ]
    }
  ]
}
```

| Field | Rule |
|---|---|
| `operation_id` | `OP-###`, scoped to the model as `UC-###` and `UME-###` are. Kept when the model is revised; a removed operation's ID is never reused |
| `caller_refs` | `actor_id`s from the boundary's use-case model, each with `interaction: automated` |
| `message` | The text of the collaboration message the operation answers. Matching ignores case and repeated spaces, as for lifecycles |
| `use_case_refs` | `use_case_id`s from the boundary's use-case model; at least one |
| `reads`, `changes` | Entity references resolved as UI entries' `domain_entity_refs` are (contract §1.1: own domain model by ID or name, shared class, or a qualified `<folder>:<Class>` reference) |
| `request`, `response` | Fields. Each field has either an `entity_ref` (optionally with a `property`) or a plain `type` for data that is not an entity's, such as a page number or an outside system's case number. `property` is free text and is not checked, since domain models do not always list properties |
| `errors` | `code` (unique within the operation) and `condition`, in plain words |

Out of scope (R-013, R-016): authentication, versioning, transport details (paths, verbs, status codes), OpenAPI export, and code generation. The `model_id`, `changelog` and `generation_note` follow the UI model's conventions.

## 4. api-model.md

The same content for people, in the UI model's style, with a `## Changelog` section:

```markdown
### Report a service request *(OP-001)*
**Called by**: Customer CRM (A-001) · **Answers**: "Report a service request"
**Reads**: Customer (E-031) · **Changes**: ServiceRequest (E-030)

| Request | From |
|---|---|
| customerId | Customer (E-031) |
| description | ServiceRequest (E-030).description |
| externalReference | string: the CRM's own case number |

| Response | From |
|---|---|
| requestId | ServiceRequest (E-030).requestId |

| Error | When |
|---|---|
| UNKNOWN_CUSTOMER | No Customer with that id |

*(Boundary: BND-STATUS-API; Ref: UC-001)*
```

The skill's script writes the `.md` from the `.json`, so the two cannot disagree.

## 5. Matching operations to the collaboration diagram

The boundary's `collaboration.md` shows the outside actors as `actor` participants that send messages into the boundary through its **entry participant**: the `boundary` participant inside the box that receives their messages (VR-1, VR-2).

- A diagram actor is linked to a use-case actor when its label (or id) equals the actor's `actor_name`, ignoring case and spaces.
- **Every message** sent to the entry participant by a diagram actor linked to an *automated* use-case actor must match exactly one operation's `message`.
- **Every operation's** `message` must be such a message, from one of its `caller_refs`.
- The following are not asked for operations: messages from people (`direct` actors), replies (`-->>`), and messages inside the boundary.
- A boundary that needs an API model must have a `collaboration.md`.

## 6. Alignment checks

`edps-model-validatealignment` loads `api-model.json` and `collaboration.md` with the other models. Every finding below is an **error** and fails the round (INVALID_INPUT), as UI model mismatches do (R-017):

| # | Finding |
|---|---|
| A1 | A software boundary with an automated actor has no `api-model.json` (missing applicable model) |
| A2 | A boundary that needs an API model has no `collaboration.md` |
| A3 | An API model on a non-software boundary, or on a software boundary with no automated actor |
| A4 | The model's `boundary_ref` does not name its boundary |
| A5 | A `caller_refs` entry is not an automated actor of the boundary's use-case model |
| A6 | A `use_case_refs` entry is not a use case of the boundary, or an operation has none |
| A7 | A `reads`, `changes` or field `entity_ref` does not resolve |
| A8 | A message from an automated actor into the entry participant matches no operation |
| A9 | An operation's `message` is not sent by its callers to the entry participant |

- An `[UNRESOLVED …]` marker in a reference is a `clarification-needed` finding (NEEDS_CLARIFICATION), as it already is for use-case and UI references.
- Findings keep the validator's present form (`F-###`, a severity, a description naming both sides).
- The round report gains two optional entries in `source_model_versions`, `api_model` and `collaboration_model`, so editing either makes a prior PASS stale. It also adds `api` to `affected_models`. Everything else in the report keeps its shape.

## 7. The new skill

- **Name and catalogue**: `edps-api-generatemodel`, **S46**, category Design & Visualization. It needs S32 (the use-case model) and a software boundary with an automated actor. In the modeling round it runs where S40 does, after S32 and before S39; S40 and S46 can run in either order.
- **SKILL.md** follows `edps-ui-generatemodel`'s structure:
  - inputs: `main.md`, the use-case model and scripts, the domain model and `collaboration.md`;
  - one operation per message from an automated actor;
  - the use case whose script contains that step;
  - entities taken from the script and the domain model;
  - errors taken from the script's exception paths;
  - revision rules that keep IDs stable.
- **Script** `api_model.py`:
  - `--check FILE` validates an `api-model.json`'s shape: fields, ID format, unique IDs and error codes;
  - `--render FILE` writes `api-model.md` from it.

  Checks that need the other models belong to the alignment validator, so they are not duplicated.
- **Gate**: `api-model.json` passes `--check` for each boundary given.
- **Unchanged** (R-006, R-012): `edps-usecase-generatemodel`, `edps-ui-generatemodel` and the screen skills, apart from one line each naming the new skill where they hand on.

## 8. Worked example

**Decision D-2, for the owner:** the existing three-level worked example is split across two skills' folders. Neither folder has domain models or collaboration diagrams; those live in the alignment fixture. I propose a **self-contained example** in the new skill's folder instead, `examples/api-only-boundary/`. It would hold one complete boundary, "Service Status API" (`BND-STATUS-API`, software), used by a "Customer CRM" (`external-system`, `automated`). Its files:
- `main.md`, `domain-model.md` (ServiceRequest E-030, Customer E-031, Technician E-032) and `collaboration.md`, where Customer CRM sends "Report a service request" and "Get the request status" to the entry participant "Status API";
- `use-case-model.json` and `.md` with UC-001 and UC-002, and their scripts;
- an empty `ui-model.json`, with a note that no person uses the boundary;
- `api-model.json` and `.md` with OP-001 and OP-002.

The alignment fixtures (T08) are copies of this boundary, each with one thing changed:

| Fixture | Change | Expected |
|---|---|---|
| `api-only-boundary` | none | PASS |
| `api-mixed-boundary` | adds a direct human actor and a UI entry (R-005) | PASS |
| `api-missing-model` | `api-model.json` removed | INVALID_INPUT (A1) |
| `api-unmatched-message` | a diagram message with no operation, and an operation answering no message | INVALID_INPUT (A8, A9) |
| `api-bad-reference` | an unknown use case and entity | INVALID_INPUT (A6, A7) |

**Decision D-3, for the owner:** the mixed boundary is shown in a fixture rather than in the worked example, to keep the example small.

## 9. What does not change

- This organization's orgModel. It has no use-case models yet, and its 11 software boundaries are used by the Developer through the AI Assistant, so nothing in it asks for an API model.
- The shape of the domain, collaboration, use-case and UI models.
- The existing fixtures, apart from `software-boundary-no-ui-required` under D-1.

## Decisions for the owner

| ID | Decision | Recommendation |
|---|---|---|
| D-1 | A scheduled trigger (`interaction: automated`) counts as a caller, so `software-boundary-no-ui-required` gains an API model and a collaboration diagram and still passes | Yes: one rule, mirroring the UI model's |
| D-2 | The worked example is a self-contained boundary in the new skill's folder, rather than an addition to the split three-level example | Yes |
| D-3 | The mixed boundary (R-005) is shown in a fixture, not in the worked example | Yes |
