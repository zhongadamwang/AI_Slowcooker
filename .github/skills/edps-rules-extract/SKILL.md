---
name: edps-rules-extract
description: Extract a project's business rules and constraints from its analysis - sanitized requirements, requirements, goals, W5H analysis and domain concepts - and propose them for the orgModel, each stated once in plain business language with its kind, strength, the model it belongs to, what it applies to and a trace-only reference to its source, as rules-proposal.json and rules-proposal.md for the owner to accept. Keeps rule IDs stable on revision, retires instead of deleting, and checks shapes with a bundled script; edps-orgmodel-update then writes the accepted rules into each model's rules.md and rules.json. Use after edps-domain-extractconcepts when a project's requirements state rules, limits, approvals or conditions, when the user asks where a process's business rules are or wants them kept in the model, or when a model's rules changed.
license: MIT
metadata:
  version: 0.1.0
  last-updated: "2026-12-30"
---

# Rules Extract

Find the business rules and constraints in a project's analysis and propose where each belongs in the orgModel. A rule is stated once, in the model it governs, so that an agent working from the orgModel has it without opening the project's source materials; its source is kept beside it for tracing only.

The shape and the checks are in [`../edps-model-validatealignment/references/cross-model-alignment-contract.md`](../edps-model-validatealignment/references/cross-model-alignment-contract.md): Section 3.5 gives the rules file, its citations and checks RL-1 to RL-10, and Section 3.6 the trace references and the context rule.

## Inputs

From the project's `artifacts/Analysis/` folder, whichever exist:

- `sanitized-requirements.md`: its **Business Rules** section (`edps-requirements-sanitize`)
- `requirements.json`: requirements tagged `constraint`, and conditions stated inside other requirements (`edps-requirements-ingest`)
- `goals.json`: its `constraints`, each with `source_refs` (`edps-goals-extract`)
- `w5h-analysis.json`: business rules under **What** (`edps-process-w5h`)
- `domain-concepts.json`: validation and business rules named with entities or business concepts (`edps-domain-extractconcepts`)

From the orgModel: the models the rules will live in (their `collaboration.md`, `domain-model.md` and, where they exist, `use-case-model.json`, `api-model.json` and `rules.json`).

## Outputs

Written into the project's `artifacts/Analysis/` folder, never into the orgModel:

- `rules-proposal.json`: what the owner accepts and `edps-orgmodel-update` applies
- `rules-proposal.md`: the same for people, written from the JSON by the script

```json
{
  "project_id": "PRJ-NN",
  "generated_at": "ISO-8601",
  "proposals": [
    {
      "action": "add | revise | retire",
      "model_path": "01/02",
      "reason": "Why this rule, this model, this change",
      "rule": {
        "rule_id": "BR-014",
        "title": "No refund after shipping",
        "statement": "An order is not refunded once it has shipped; the customer returns it instead.",
        "kind": "business-rule",
        "strength": "must",
        "applies_to": [{ "type": "participant", "ref": "Refunds" }, { "type": "entity", "ref": "Order" }],
        "sources": [{ "type": "requirement", "project": "PRJ-NN", "requirement": "R-004",
                      "document": "OrgDocument/projects/NN - Name/artifacts/Analysis/requirements.md",
                      "quote": "Shipped orders are returned, not refunded." }],
        "status": "active"
      }
    }
  ],
  "not_rules": [
    { "text": "Launch before March", "reason": "A project deadline; it stays in the goals", "source": { "type": "requirement", "...": "..." } }
  ]
}
```

| Field | Rule |
|---|---|
| `rule_id` | `BR-###`, one sequence across the whole orgModel. A revised or moved rule keeps its ID; a new one takes the next free number (`--next-id`) |
| `statement` | One or two sentences a business reader understands without anything else. No requirement IDs, project IDs or links (RL-5): those go in `sources` |
| `kind` | `business-rule` (how the process is run), `entity-constraint` (an entity's data, identity, values or states), `external-constraint` (law, regulation, contract, an adopted standard) |
| `strength` | `must`, or `should` for a recommendation |
| `applies_to` | `process`, or a `participant`, `entity`, `transition` (`Class: From --> To`), `use-case` or `operation` of the rule's model |
| `sources` | `requirement`, `document`, `decision`, or `unknown` with a note saying what was searched. A `quote` of at most 300 characters, copied exactly, when it helps |
| `not_rules` | Every candidate left out, with the reason, so the owner sees what was judged |

## Workflow

### 1. Collect the candidates

Read each input that exists and list every statement that says what must, must not, may only or should happen, or what a value, an identity or a state must respect. Keep, for each, where it was found: the requirement ID and document, or the document and section.

### 2. Decide what is a rule

For each candidate:

- **A rule** governs how the organization runs its process or what its data must respect, beyond this project. Give it a `kind` and a `strength`.
- **Not a rule**: a constraint of this project only (budget, deadline, a mandated technology), which stays in the goals; a design decision about how a model or a system is built; a step of the process, which belongs in the process or use-case model; a restatement of a rule the orgModel already has, which becomes a citation instead. Record it under `not_rules` with the reason.

Write the statement in plain business language. When a source's wording is vague or stronger than what it supports, state what the source supports and say so in `reason`. Never invent a rule the sources do not state; ask the owner instead.

### 3. Choose its home and targets

Read the orgModel models the rule could belong to. Its home is the **lowest model whose own content it governs**: the model whose participants, entities, transitions, use cases or operations it names. A rule about a whole process lives in that process's root with `applies_to: [{ "type": "process" }]`. A rule governs its home and every model below it, so never propose the same rule for a parent and a child; a child that needs a parent's rule cites it.

Name each target exactly as the model does: a participant by its id in `collaboration.md`, an entity by its class name (or `<folder>:<Class>` for a class of another model of the process), a transition as `Class: From --> To` from the class's lifecycle.

### 4. Preserve identity on revision

When the orgModel already has rules:

- A candidate that restates an existing rule is not proposed again. If its wording or targets changed, propose `revise` with the existing `rule_id`.
- A rule the sources no longer support is proposed as `retire`, with `replaced_by` when another rule takes its place. Never propose deleting a rule: a retired rule stays in its file so its ID is never reused.
- Give new rules the next free numbers:

```bash
python3 .github/skills/edps-rules-extract/scripts/rules_model.py --next-id OrgDocument/orgModel
```

### 5. Write and check

Write `rules-proposal.json`, then check it and write the Markdown from it:

```bash
python3 .github/skills/edps-rules-extract/scripts/rules_model.py --check "OrgDocument/projects/[NN] - [Project Name]/artifacts/Analysis/rules-proposal.json"
python3 .github/skills/edps-rules-extract/scripts/rules_model.py --render "OrgDocument/projects/[NN] - [Project Name]/artifacts/Analysis/rules-proposal.json"
```

Never edit `rules-proposal.md` by hand; render it again.

### 6. Hand over

Show the owner `rules-proposal.md`: the proposed rules by model, and the candidates judged not to be rules. In solo mode the developer accepts it, stated explicitly. `edps-orgmodel-update` then applies the accepted proposals: it writes each model's `rules.json`, renders its `rules.md`, replaces the domain model's Business Rules list with a pointer, and runs the checks.

## Check the orgModel's rules

`check_rules.py` checks every `rules.json` in the orgModel and every citation of a rule (contract Section 3.5, RL-1 to RL-10), for the whole tree or one model folder. `edps-orgmodel-update` runs it after applying rules, and the alignment round runs it for its boundaries, where its errors fail the round and its warnings do not:

```bash
python3 .github/skills/edps-rules-extract/scripts/check_rules.py OrgDocument/orgModel
python3 .github/skills/edps-rules-extract/scripts/check_rules.py OrgDocument/orgModel --folder 01/06 --json
```

Errors: a bad shape or `model_path` (RL-1), an ID used twice (RL-2), a target not in the rule's model (RL-3), a missing source (RL-4), a project ID or link in a statement (RL-5), a citation of a missing, retired or out-of-scope rule (RL-8). Warnings: a rule that applies to nothing (RL-6), the same statement in two models (RL-7), a Business Rules section that still lists rules or names IDs `rules.json` does not have (RL-9), a link into a project's `artifacts/` outside a trace place (RL-10). An `[UNRESOLVED` marker in a target or citation needs clarification.

`apply_rules.py` is the write `edps-orgmodel-update` makes for an accepted proposal; see that skill's Rules section.

## Quality checks

- Every statement makes sense without opening its source, and contains no requirement ID, project ID or link.
- Every rule has at least one source; an `unknown` source says what was searched.
- Every rule's home is the lowest model it governs, and its targets are named as that model names them.
- No rule is proposed twice, or proposed again when the orgModel already has it.
- Existing rule IDs are kept; new IDs are the next free numbers; nothing is deleted.
- Every candidate left out is listed under `not_rules` with its reason.
- `rules-proposal.md` was written by `--render` from the current JSON.

## Tests

```bash
python3 -m unittest discover -s .github/skills/edps-rules-extract/scripts -p "test_*.py"
```

## Integration

**Upstream**: `edps-requirements-sanitize`, `edps-requirements-ingest`, `edps-goals-extract`, `edps-process-w5h`, `edps-domain-extractconcepts` (the candidates); the orgModel's existing models (homes and targets)

**Downstream**: `edps-orgmodel-update` (applies accepted proposals); `edps-usecase-generatemodel`, `edps-api-generatemodel` and `edps-entity-lifecycle` (cite rules by ID); `edps-model-validatealignment` (checks rules and citations)
