---
name: edps-api-generatemodel
description: Generate or revise the API Model of a software-typed boundary that other systems use - one operation per message an automated actor sends into the boundary in its collaboration diagram, each traced to its callers, use case, the domain entities it reads and changes, its request and response data and its errors - written as api-model.json and api-model.md beside the boundary's UI model. Keeps operation IDs stable on revision and checks the file's shape with a bundled script. Use after edps-usecase-generatemodel for a software boundary with an automated actor, when the user asks how a system used only by other systems is modelled or which operations a boundary offers, or when a boundary's use-case, domain or collaboration model changed; edps-model-validatealignment then checks it against the other models.
license: MIT
metadata:
  version: 1.0.0
  last-updated: "2026-12-27"
---

# API Generate Model

Produce a boundary's API Model from evidence. Its collaboration diagram shows which messages other systems send into the boundary; its use cases say why; its domain model says which entities each one touches. A boundary used by people has a UI model of its screens; a boundary used by other systems has an API model of its operations, and one used by both has both.

The shape and the rules are in [`../edps-model-validatealignment/references/cross-model-alignment-contract.md`](../edps-model-validatealignment/references/cross-model-alignment-contract.md): Section 2.3 says which boundaries need an API model, Section 3.4 gives the shape, the matching rule and the checks. `edps-model-validatealignment` checks the result at the end of the modeling round; produce only compliant operations and do not rely on the validator to catch them.

## Inputs

- **Required**: the boundary's `main.md`, for `boundary_type` in its `## System Boundary` section
- **Required**: the boundary's `use-case-model.json` and `use-case-scripts/` (from `edps-usecase-generatemodel`)
- **Required**: the boundary's `collaboration.md`, for the messages outside actors send into it
- **Required**: the boundary's `domain-model.md`
- **On revision**: the boundary's existing `api-model.json`

## Outputs

Written into the boundary's own folder, beside `ui-model.json`:

- `api-model.json`: read by `edps-model-validatealignment`
- `api-model.md`: the same model for people, written from the JSON by the script

```json
{
  "model_id": "APIM-ORDER-API",
  "boundary_ref": "BND-ORDER-API",
  "source_use_case_model": "use-case-model.json",
  "source_domain_model": "domain-model.md",
  "source_collaboration": "collaboration.md",
  "generated_at": "ISO-8601",
  "changelog": [{ "version": "1.0", "date": "2026-01-01", "change": "Initial generation from use-case-model.json (UCM-ORDER-API)" }],
  "operations": [
    {
      "operation_id": "OP-001",
      "name": "Place an order",
      "caller_refs": ["A-001"],
      "message": "Place an order",
      "use_case_refs": ["UC-001"],
      "reads": ["E-002"],
      "changes": ["E-001"],
      "request": [
        { "name": "customerId", "entity_ref": "E-002" },
        { "name": "externalReference", "type": "string", "description": "The caller's own order number" }
      ],
      "response": [{ "name": "orderId", "entity_ref": "E-001", "property": "orderId" }],
      "errors": [{ "code": "UNKNOWN_CUSTOMER", "condition": "No Customer with that id", "rule_ref": "BR-012" }]
    }
  ]
}
```

| Field | Rule |
|---|---|
| `operation_id` | `OP-###`, scoped to this model. Kept on revision; a removed operation's ID is never reused |
| `caller_refs` | `actor_id`s of this boundary's use-case model, each with `interaction: automated` |
| `message` | The text of the collaboration message the operation answers |
| `use_case_refs` | At least one `use_case_id` of this boundary's use-case model |
| `reads`, `changes` | Entity references, resolved as UI entries' `domain_entity_refs` are (contract Section 1.1) |
| `request`, `response` | Fields, each with an `entity_ref` (optionally a `property`) or a plain `type` for data that is not an entity's |
| `errors` | A `code`, unique within the operation, and the `condition` in plain words; `rule_ref` when a rule of this boundary or an ancestor states the condition (contract Section 3.5) |
| `generation_note` | Only when a decision needs explaining |

Authentication, versioning, transport details (paths, verbs, status codes), an OpenAPI export and code generation are out of scope.

## Workflow

### 0. Check that the boundary needs an API model

Read `boundary_type` from `main.md` and the actors from `use-case-model.json`.

- **Absent or `unknown`**: stop. Ask whether the boundary is software and record the answer in `main.md`; never infer it.
- **`non-software`**: stop. An API model may not exist here.
- **`software` with no actor whose `interaction` is `automated`**: stop. Only people use the boundary; it needs a UI model, not an API model. Do not write one.
- **`software` with an `automated` actor** (another system, or a scheduled trigger): continue.

If `use-case-model.json` does not exist, stop and run `edps-usecase-generatemodel` first.

### 1. Find the incoming messages

In `collaboration.md`, find the entry participant: the `boundary` participant inside the box that the `actor` participants send messages to. Link each diagram actor to a use-case actor by label or id against `actor_name`, ignoring case and spaces. List every message a linked `automated` actor sends to the entry participant, in diagram order. Leave out messages from `direct` actors (they belong to the UI model), replies (`-->>`) and messages between participants inside the box.

If an automated actor has no participant in the diagram, or the diagram has no entry participant, stop and say so: the collaboration diagram must show how the other system reaches the boundary.

### 2. One operation per message

For each message, write one operation:

- `message`: the message text exactly; `name`: the same, or a shorter form of it
- `caller_refs`: the automated actors that send it
- `use_case_refs`: the use case whose script describes that step; read the Main Flow of the scripts whose primary actor is the caller
- `reads` and `changes`: the entities that step's script lines cite, split by whether the step only looks them up or records something
- `request` and `response`: what the caller supplies and gets back, as fields of those entities wherever they are; a plain `type` only for data no entity holds
- `errors`: one per Alternative / Exception path of the script that stops the step, with a short upper-case code; when the path cites a rule (`*(Rule: BR-###)*`), give the error that `rule_ref`

Use only entity IDs the scripts cite and the domain model defines. Never cite an entity of another boundary.

### 3. Preserve identity on revision

When `api-model.json` already exists:

- Keep every `operation_id` with the message it answers. Give new operations the next unused number.
- Regenerate an operation whose inputs changed, and say what changed in the changelog.
- If an operation's message, use case or entity no longer exists, do not delete it silently or re-point it at a guess. Mark the reference, for example `"UC-004 [UNRESOLVED — see changelog]"`, and explain in the changelog; `edps-model-validatealignment` reports the marker as needing clarification.

### 4. Write and check

Write `api-model.json`, then check its shape and write the Markdown from it:

```bash
python3 .github/skills/edps-api-generatemodel/scripts/api_model.py --check <boundary folder>/api-model.json
python3 .github/skills/edps-api-generatemodel/scripts/api_model.py --render <boundary folder>/api-model.json
python3 .github/skills/edps-workflow-orchestrator/scripts/run_gate.py edps-api-generatemodel \
    --project "OrgDocument/projects/[NN] - [Project Name]" --boundary <boundary folder>
```

`--render` names actors and entities from the boundary's `use-case-model.json` and `domain-model.md`. Never edit `api-model.md` by hand; render it again. Then, at the end of the modeling round, run `edps-model-validatealignment`.

## Quality checks

- An API model only for a software boundary with an automated actor.
- Every message an automated actor sends into the entry participant has exactly one operation, and every operation answers one.
- Every operation names its callers and at least one use case; every entity reference is defined in this boundary's domain model or shared with its process.
- Every `rule_ref` names an active rule of this boundary or an ancestor.
- Existing `operation_id`s are unchanged for operations that still apply.
- `api-model.md` was written by `--render` from the current JSON.

## Worked example

[`examples/api-only-boundary/`](examples/api-only-boundary/) is one complete boundary, "Service Status API" (`BND-STATUS-API`, software), used only by a customer's CRM system (`external-system`, `automated`). Its collaboration diagram shows two messages the CRM sends into the entry participant "Status API"; its API model has one operation for each (OP-001 *Report a service request*, OP-002 *Get the request status*), traced to use cases UC-001 and UC-002 and to the entities they read and change. Its UI model is empty, with a note that no person uses the boundary. It passes alignment, and `edps-model-validatealignment`'s `api-*` fixtures are copies of it with one thing changed.

## Tests

```bash
python3 -m unittest discover -s .github/skills/edps-api-generatemodel/scripts -p "test_*.py"
```

## Integration

**Upstream**: `edps-usecase-generatemodel` (use cases, actor interaction), `edps-diagram-generatecollaboration` (the collaboration diagram and its entry participant), `edps-domain-extractconcepts` / `edps-domain-alignentities` (domain model), `edps-hierarchy-management` (boundary folder and `boundary_type`)

**Alongside**: `edps-ui-generatemodel`, for the people who use the same boundary

**Downstream**: `edps-model-validatealignment`
