# Entity Lifecycle Format 1.0

**Status**: Normative for `scripts/lifecycle_format.py` and `scripts/check_lifecycles.py`
**Last Updated**: 2026-12-25

A business entity's **lifecycle** is the set of states it moves through and the transitions between them. It is written as a Mermaid `stateDiagram-v2` block in the `domain-model.md` that defines the entity's class (its home), so it sits beside the class and renders as a diagram on GitHub.

## The Lifecycles Section

A `## Lifecycles` section comes right after `## Entities` (and `## Exposed from Sub-Domains`, when the model has it), before `## Relationships to Other Models` and `## Business Rules`. Each lifecycle has its own `### <Class>` heading and exactly one mermaid block. Entities ruled out go in a `### Without a lifecycle` table.

````markdown
## Lifecycles

### Ticket

```mermaid
stateDiagram-v2
    [*] --> Open : Write the ticket
    Open --> Closed : Close the ticket / Resolve it
    Closed --> Open : (reopened by the customer)
    Closed --> [*]
```

**Changes without a state change**: Add a note / Tag the ticket

### Without a lifecycle

| Class | Reason |
|---|---|
| Reply | Written once, never changed |
````

- **Home only.** A class is defined in a file when its Entities table row says `here` in the `Defined` column (every row, when the table has no such column; the classes the class diagram gives a body, when there is no table). A lifecycle lives only there; levels that use the class write nothing, and the checks find the home through the hierarchy metadata.
- **Nothing else changes.** Adding, editing or removing lifecycles touches only this section.

## Transitions and Messages

A transition's label, after the colon, says what causes it:

| Label | Means |
|---|---|
| `Close the ticket` | The message with this text, sent to an entity of this class in a collaboration diagram. Texts match ignoring case and repeated spaces |
| `Close the ticket / Resolve it` | Any of several messages, separated by ` / ` |
| `(reopened by the customer)` | A cause that is not a message, on purpose; never checked against the diagrams |
| none | Allowed only into the final state (`Closed --> [*]`) |

A message that changes the entity's data but not its state is listed once, under the diagram, on a `**Changes without a state change**:` line (several separated by ` / `).

A transition that a business rule governs cites the rule, under the diagram, on a `**Transition rules**:` line: `Proposed --> Rejected: BR-026`, several rules as `BR-026, BR-027`, several transitions separated by ` · `. The rule lives in the `rules.json` of this model or one above it (`edps-rules-extract`); its statement is not repeated here.

## Supported Subset

`stateDiagram-v2` as the first line; `direction`; `[*]` as the initial (source) or final (target) state; transitions `A --> B` with an optional `: label`; state declarations `A`, `A : description` and `state "Display name" as A`; `%%` comments; `note left|right of A : text` and note blocks closed by `end note`. Anything else, such as composite states, forks, joins and choices, is reported as unsupported (LC-1).

## Which Entities Need a Lifecycle

An entity needs a lifecycle when its class has a `status` or `state` property, or a collaboration diagram sends it a message with a deliverable verb other than one that creates it (`write`, `create`, `draft`, `generate`, `produce`). Deliverable verbs are `edps-process-navigator`'s list and the organization's `navigator-settings.json` override; the first word of a message is its verb. An entity can be given a lifecycle by choice, or ruled out in the `Without a lifecycle` table.

## Checks

| Code | Level | Reports |
|---|---|---|
| LC-1 | error | A Lifecycles block that cannot be read, or uses syntax outside the supported subset |
| LC-2 | error | A lifecycle, or a `Without a lifecycle` row, for a class not defined in that file; or a class given more than once |
| LC-3 | error | A lifecycle without exactly one initial transition (`[*] --> State`) |
| LC-4 | error | A state that cannot be reached from the initial state |
| LC-5 | warning | A message that changes an entity and matches no transition or "changes without a state change" entry of its class's lifecycle |
| LC-6 | warning | A transition label that names a message no collaboration diagram sends to that class |
| LC-7 | warning | A transition without a label, other than into the final state |
| LC-8 | warning | An entity that needs a lifecycle and has neither a lifecycle nor a `Without a lifecycle` row |
| LC-9 | error | A `Transition rules` entry that is not `From --> To: BR-###`, names a transition the lifecycle does not have, or cites a rule that does not exist, is retired, or is not in this model or one above it |

Errors fail the check; warnings are reported and never fail it.
