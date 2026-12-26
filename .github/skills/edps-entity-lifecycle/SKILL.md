---
name: edps-entity-lifecycle
description: Read and check the lifecycles of an organization's business entities - one Mermaid stateDiagram-v2 per entity in a Lifecycles section of the domain-model.md where its class is defined in OrgDocument/orgModel, each transition labelled with the collaboration-diagram message that causes it. Reports unreadable or unsupported blocks, lifecycles for classes defined elsewhere, a missing or repeated initial state, unreachable states and unlabelled transitions; warns where a lifecycle and the messages disagree, both ways; and lists the entities that need a lifecycle (a status or state property, or changed by a message) with the owner's decision for each. Use when the user wants entity lifecycles or state machines written, checked or explained, wants to know which entities need one, or after editing a domain model or collaboration diagram that has lifecycles.
license: MIT
metadata:
  version: 0.2.0
  last-updated: "2026-12-26"
---

# Entity Lifecycle

Describe how each business entity changes over time. An entity whose state changes gets a lifecycle: a state diagram kept beside its class in the domain model that defines it, with each transition naming the message that causes it, so the lifecycle and the collaboration diagrams can be checked against each other.

> **Status**: reads and checks lifecycles (LC-1 to LC-8) and lists the entities that need one. Draft proposals are being added.

## Inputs

- Each model's `domain-model.md` in `OrgDocument/orgModel`, and the organization's own.
- Each model's `collaboration.md`: the messages sent to entity participants.
- Each process's `hierarchy-metadata.json`, for a participant whose class differs from its id (`domain_class`), written by `edps-hierarchy-management`.
- `edps-process-navigator`'s deliverable verbs and the organization's `navigator-settings.json` override, which decide whether a message changes an entity.

## Outputs

Findings with a code, level, file, line, class and message, as text or JSON (`--json`), and optionally a JSON report file (`--report`). Nothing is written into the orgModel.

## Format

A `## Lifecycles` section right after `## Entities`, with one `### <Class>` heading and one `stateDiagram-v2` block per lifecycle, a transition label naming the message that causes it (`(…)` for a cause that is not a message), and a `### Without a lifecycle` table for entities ruled out. Full rules, the supported subset of Mermaid and the check codes: [references/lifecycle-format.md](references/lifecycle-format.md).

## Check

```bash
python3 .github/skills/edps-entity-lifecycle/scripts/check_lifecycles.py
```

Reads every `domain-model.md` and `collaboration.md` under `--orgmodel` (default `OrgDocument/orgModel`). A participant's class is its metadata node's `domain_class`, else its id; a class's home is the `domain-model.md` that defines it, and its lifecycle there covers the messages sent to it from every level.

| Code | Level | Reports |
|---|---|---|
| LC-1 | error | A block that cannot be read, or syntax outside the supported subset |
| LC-2 | error | A lifecycle or `Without a lifecycle` row for a class not defined in the file, or a class given twice |
| LC-3 | error | Not exactly one initial transition (`[*] --> State`) |
| LC-4 | error | A state that cannot be reached from the initial state |
| LC-5 | warning | A message that changes an entity and matches no transition or "changes without a state change" entry |
| LC-6 | warning | A transition naming a message no collaboration diagram sends to that class |
| LC-7 | warning | A transition without a label, other than into the final state |
| LC-8 | warning | An entity that needs a lifecycle and has neither one nor a `Without a lifecycle` row |

| Option | Meaning |
|---|---|
| `--orgmodel DIR` | orgModel folder to check (default `OrgDocument/orgModel`) |
| `--needs` | List the entities that need a lifecycle, the reasons, and the decision recorded for each |
| `--json` | Print the findings (or, with `--needs`, the list) as JSON |
| `--report FILE` | Also write a JSON report: error and warning counts, counts per code, the lifecycles, the list and the findings |

Exit code 1 when there is an error; warnings never fail the check. To check single files for structure only: `scripts/lifecycle_format.py FILE …`.

## Tests

```bash
python3 -m unittest discover -s .github/skills/edps-entity-lifecycle/scripts -p "test_*.py"
```

## Integration

**Upstream**: `edps-hierarchy-management` (hierarchy metadata, class homes), `edps-documentation-automation` and `edps-orgmodel-update` (they write the domain models and collaboration diagrams it reads)

**Downstream**: whoever reviews or edits the domain models
