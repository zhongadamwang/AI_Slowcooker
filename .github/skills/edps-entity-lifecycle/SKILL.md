---
name: edps-entity-lifecycle
description: Read and check the lifecycles of an organization's business entities - one Mermaid stateDiagram-v2 per entity in a Lifecycles section of the domain-model.md where its class is defined in OrgDocument/orgModel, each transition labelled with the collaboration-diagram message that causes it. Reports unreadable or unsupported blocks, lifecycles for classes defined elsewhere, a missing or repeated initial state, unreachable states and unlabelled transitions. Use when the user wants entity lifecycles or state machines written, checked or explained, wants to know which entities need one, or after editing a domain model or collaboration diagram that has lifecycles.
license: MIT
metadata:
  version: 0.1.0
  last-updated: "2026-12-25"
---

# Entity Lifecycle

Describe how each business entity changes over time. An entity whose state changes gets a lifecycle: a state diagram kept beside its class in the domain model that defines it, with each transition naming the message that causes it, so the lifecycle and the collaboration diagrams can be checked against each other.

> **Status**: reads Lifecycles sections and checks their structure (LC-1 to LC-4, LC-7). The checks against the collaboration diagrams, the list of entities that need a lifecycle, and draft proposals are being added.

## Inputs

- Each model's `domain-model.md` in `OrgDocument/orgModel`, and the organization's own.

## Outputs

Findings with a code, level, file, line, class and message, as text or JSON (`--json`). Nothing is written.

## Format

A `## Lifecycles` section right after `## Entities`, with one `### <Class>` heading and one `stateDiagram-v2` block per lifecycle, a transition label naming the message that causes it (`(…)` for a cause that is not a message), and a `### Without a lifecycle` table for entities ruled out. Full rules, the supported subset of Mermaid and the check codes: [references/lifecycle-format.md](references/lifecycle-format.md).

## Check

```bash
python3 .github/skills/edps-entity-lifecycle/scripts/lifecycle_format.py $(find OrgDocument/orgModel -name domain-model.md)
```

| Code | Level | Reports |
|---|---|---|
| LC-1 | error | A block that cannot be read, or syntax outside the supported subset |
| LC-2 | error | A lifecycle or `Without a lifecycle` row for a class not defined in the file, or a class given twice |
| LC-3 | error | Not exactly one initial transition (`[*] --> State`) |
| LC-4 | error | A state that cannot be reached from the initial state |
| LC-7 | warning | A transition without a label, other than into the final state |

Exit code 1 when any file has an error; warnings never fail the check.

## Tests

```bash
python3 -m unittest discover -s .github/skills/edps-entity-lifecycle/scripts -p "test_*.py"
```

## Integration

**Upstream**: `edps-hierarchy-management` (hierarchy metadata, class homes), `edps-documentation-automation` and `edps-orgmodel-update` (they write the domain models and collaboration diagrams it reads)

**Downstream**: whoever reviews or edits the domain models
