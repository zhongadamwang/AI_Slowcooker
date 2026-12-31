---
name: edps-entity-lifecycle
description: Read and check the lifecycles of an organization's business entities - one Mermaid stateDiagram-v2 per entity in a Lifecycles section of the domain-model.md where its class is defined in OrgDocument/orgModel, each transition labelled with the collaboration-diagram message that causes it. Reports unreadable or unsupported blocks, lifecycles for classes defined elsewhere, a missing or repeated initial state, unreachable states and unlabelled transitions; warns where a lifecycle and the messages disagree, both ways; lists the entities that need a lifecycle (a status or state property, or changed by a message) with the owner's decision for each; and drafts a lifecycle from the messages, adding it to the class's home on request. Use when the user wants entity lifecycles or state machines written, checked or explained, wants to know which entities need one, or after editing a domain model or collaboration diagram that has lifecycles.
license: MIT
metadata:
  version: 1.0.0
  last-updated: "2026-12-26"
---

# Entity Lifecycle

Describe how each business entity changes over time. An entity whose state changes gets a lifecycle: a state diagram kept beside its class in the domain model that defines it, with each transition naming the message that causes it, so the lifecycle and the collaboration diagrams can be checked against each other.

## Inputs

- Each model's `domain-model.md` in `OrgDocument/orgModel`, and the organization's own.
- Each model's `collaboration.md`: the messages sent to entity participants.
- Each process's `hierarchy-metadata.json`, for a participant whose class differs from its id (`domain_class`), written by `edps-hierarchy-management`.
- `edps-process-navigator`'s deliverable verbs and the organization's `navigator-settings.json` override, which decide whether a message changes an entity.

## Outputs

Findings with a code, level, file, line, class and message, as text or JSON (`--json`), and optionally a JSON report file (`--report`). The check writes nothing into the orgModel; only `propose_lifecycle.py --apply` does, and only into a Lifecycles section.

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
| LC-9 | error | A `**Transition rules**:` entry that is badly written, names a transition the lifecycle lacks, or cites a rule that does not exist, is retired, or is not in the lifecycle's model or one above it |

| Option | Meaning |
|---|---|
| `--orgmodel DIR` | orgModel folder to check (default `OrgDocument/orgModel`) |
| `--needs` | List the entities that need a lifecycle, the reasons, and the decision recorded for each |
| `--json` | Print the findings (or, with `--needs`, the list) as JSON |
| `--report FILE` | Also write a JSON report: error and warning counts, counts per code, the lifecycles, the list and the findings |

Exit code 1 when there is an error; warnings never fail the check. To check single files for structure only: `scripts/lifecycle_format.py FILE …`.

## Propose

```bash
python3 .github/skills/edps-entity-lifecycle/scripts/propose_lifecycle.py --class <Class>           # preview
python3 .github/skills/edps-entity-lifecycle/scripts/propose_lifecycle.py --undecided --apply       # add drafts
```

Drafts a lifecycle from the messages that change the entity, in the diagrams' order: the first message with a creating verb (`write`, `create`, `draft`, `generate`, `produce`) leads into `Created` (`(created elsewhere)` when there is none); each other changing message leads to a state named after its verb (`Update status` → `Updated`, `Mark implemented` → `Implemented`), messages with the same verb sharing one state; later creating messages go on the "changes without a state change" line. A draft passes the checks, and its first line says it was proposed: review the states and transitions, then remove that line.

| Option | Meaning |
|---|---|
| `--class NAME` | Draft for this class; repeatable |
| `--undecided` | Draft for every entity that needs a lifecycle and has no decision yet; nothing to do, and exit 0, when every one has |
| `--apply` | Add each draft to the Lifecycles section of its class's home `domain-model.md`, after its other lifecycles and before the `Without a lifecycle` table, creating the section after Entities when missing; nothing else in the file changes. A class that already has a lifecycle or a `Without a lifecycle` row is left alone |
| `--orgmodel DIR` | orgModel folder (default `OrgDocument/orgModel`) |

## Gate

```bash
python3 .github/skills/edps-entity-lifecycle/scripts/check_lifecycles.py --report "<project>/artifacts/<folder>/lifecycle-check.json"
python3 .github/skills/edps-workflow-orchestrator/scripts/run_gate.py edps-entity-lifecycle \
    --project "OrgDocument/projects/[NN] - [Project Name]"
```

The gate reads the report in the project's `artifacts/`: it must be in format 1.0 with no errors (hard), and every entity that needs a lifecycle should have a decision (soft).

## Tests

```bash
python3 -m unittest discover -s .github/skills/edps-entity-lifecycle/scripts -p "test_*.py"
```

## Integration

**Upstream**: `edps-hierarchy-management` (hierarchy metadata, `domain_class`), `edps-process-navigator` (deliverable verbs)

**Kept by**: `edps-documentation-automation` and `edps-orgmodel-update` keep a model's Lifecycles section when they write its `domain-model.md`, and run `check_lifecycles.py` after writing a domain model or collaboration diagram; `edps-hierarchy-management`'s `place_classes.py` moves a lifecycle with its class when the class's home changes

**Downstream**: whoever reviews or edits the domain models
