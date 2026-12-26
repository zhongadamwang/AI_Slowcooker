# Entity Lifecycles — Design

**Project**: PRJ-14 Add state machine
**Task**: [T01](../../tasks/T01-lifecycle-design.md)
**Date**: 2026-12-25
**Status**: Approved by the owner, 2026-12-25
**Covers**: R-001, R-005 to R-010, R-015, R-016, R-021; settles what OQ-1 to OQ-4 left open

## 1. Where a lifecycle lives

A new section, **`## Lifecycles`**, in the `domain-model.md` where the entity's class is defined (its home: `Defined: here` in the Entities table). It comes right after `## Entities`, before `## Relationships to Other Models` and `## Business Rules`. Each lifecycle has its own heading, `### <Class>`, and one Mermaid `stateDiagram-v2` block; GitHub draws it as a diagram.

```markdown
## Entities
…
## Lifecycles

### ChangeRecord
<one stateDiagram-v2 block>

### Without a lifecycle
| Class | Reason |
|---|---|
…
## Relationships to Other Models
```

- **Home only (R-008).** A level that uses a class defined elsewhere (master data, or an ancestor's class) writes nothing: its Entities table already links to the home, and the check finds the home's lifecycle through the hierarchy metadata (`domain_classes`). A lifecycle under a class not defined in that file is an error.
- **Nothing else changes (R-021).** Adding, editing or removing lifecycles touches only this section. The class diagram, the Entities table and the other sections stay byte for byte as they were.
- **Out of scope (R-005, R-006).** The map and navigator do not show lifecycles in this project, and processes get no state machines; only business entities do.

## 2. How a transition names its message (R-010)

A transition's label is the text of the message that causes it, as written in a collaboration diagram, after the colon:

```
Recorded --> Implemented : Mark implemented
```

- **Matching**: the label matches a message when the message goes to an entity of that class (in any collaboration diagram where it is a participant) and the texts are equal, ignoring case and repeated spaces. `Update status` does not match `Update status and criteria`: each is its own message.
- **Several messages**: separate them with ` / ` — `InProgress --> Complete : Update status and criteria / Update status`.
- **On purpose, without a message**: a label in parentheses says what causes the transition when no message does, for example `(decided by the Project Owner)` or `(created with the task breakdown)`. It is not checked against the diagrams and never warns. It is also a hint that a message may be missing from the model.
- **No label**: allowed only into the final state (`Implemented --> [*]`). Any other transition without a label warns.
- **Changes that keep the state**: a message that changes the entity's data but not its state (TaskFile's `Record the issue number`) goes on one line under the diagram, so it is not reported as unmatched:

  ```markdown
  **Changes without a state change**: Record the issue number
  ```

## 3. Entities that need no lifecycle (R-015, R-016)

**Rule.** An entity needs a lifecycle when its class has a `status` or `state` property, or a message changes it with a deliverable verb other than one that creates it (`write`, `create`, `draft`, `generate`, `produce`). Entities that are only ever written, enumerations and reference data do not.

On this orgModel the rule lists **11 entities**: ChangeRecord, FeedbackItem, GitHubIssue, HierarchyMetadata, ModelFolder, OrgModel, ProcessNode, ProjectRecord, ProjectState, SkillRegistry, TaskFile. Forty-three others are only ever written and are not listed.

**The owner's decision** is kept in the home's Lifecycles section. An entity on the list that the owner rules out goes in a `### Without a lifecycle` table with its reason; the check then never asks for it again. An entity not on the list can still be given a lifecycle by choice.

## 4. The checks (R-011 to R-013, R-018)

Codes start with `LC`. Errors make the check fail; warnings are reported and never fail it (R-013).

| Code | Level | Reports |
|---|---|---|
| LC-1 | error | A Lifecycles block that cannot be read, or uses syntax outside the supported subset (below) |
| LC-2 | error | A lifecycle, or a `Without a lifecycle` row, for a class not defined in that file; or a class given both |
| LC-3 | error | A lifecycle without exactly one initial transition (`[*] --> State`) |
| LC-4 | error | A state that cannot be reached from the initial state |
| LC-5 | warning | A message that changes an entity (deliverable verb) and matches no transition or "changes without a state change" line of its class's lifecycle |
| LC-6 | warning | A transition label that names a message no collaboration diagram sends to that class |
| LC-7 | warning | A transition without a label, other than into the final state |
| LC-8 | warning | An entity the rule lists that has neither a lifecycle nor a `Without a lifecycle` row |

**Supported subset** of `stateDiagram-v2`: `direction`, `[*]`, transitions `A --> B` with an optional `: label`, `state "Display name" as A`, `%%` comments, and `note … of A` lines and blocks. Composite states, forks, joins and choices are reported under LC-1 for now; none of the worked examples needs them.

**Verbs (R-014).** Deliverable verbs come from `edps-process-navigator`'s list and the organization's `navigator-settings.json` override, read through that skill's own loader so the two never disagree. The first word of a message's text is its verb.

## 5. The new skill

**`edps-entity-lifecycle`** (S45), organization-generic, with:

| Script | Does |
|---|---|
| `lifecycle_format.py` | Reads the Lifecycles section of a `domain-model.md`; the structural checks LC-1 to LC-4 |
| `check_lifecycles.py` | Checks every lifecycle of an orgModel against its collaboration diagrams (LC-1 to LC-8); `--needs` lists the entities the rule finds, with the reason for each; `--json` |
| `propose_lifecycle.py` | Drafts a lifecycle for one class from its status values and the messages that change it; previews by default, `--apply` writes it into the home's Lifecycles section and nothing else |

Plus a completion gate (no LC errors over the orgModel), a catalogue entry in `edps-workflow-orchestrator`, rows in INDEX and README, and the integration suite.

**What the existing skills must keep (T06).** `edps-documentation-automation` and `edps-orgmodel-update` keep an existing Lifecycles section when they write a `domain-model.md`, and run `check_lifecycles.py` after writing a domain model or collaboration diagram, reporting its warnings. `edps-hierarchy-management`'s class placement (`place_classes.py`) moves a class's lifecycle with the class when its home changes.

## 6. Worked examples

Both follow the rules above and render on GitHub.

### TaskFile (01/01, Project Initialization and Tracking)

```mermaid
stateDiagram-v2
    [*] --> NotStarted : (created with the task breakdown)
    NotStarted --> InProgress : Update status and criteria / Update status
    InProgress --> Blocked : Update status and criteria / Update status
    Blocked --> InProgress : Update status and criteria / Update status
    InProgress --> Complete : Update status and criteria / Update status
    Complete --> [*]
```

**Changes without a state change**: Record the issue number

- The states are the values task tracking uses: Not Started, In Progress, Blocked, Complete.
- No message at 01/01 creates a task file, so the initial transition says, in parentheses, where it comes from.
- `Update status and criteria` (planning and tracking) and `Update status` (the GitHub sync) both move a task between any two of its states.

Check by hand: LC-1 to LC-4 pass (one initial state, all four reachable). LC-5: all three changing messages are covered. LC-6: both labels are messages to TaskFile in 01/01. LC-7: only `Complete --> [*]` is unlabelled.

### ChangeRecord (01/06, Process, Change and Model Integration)

```mermaid
stateDiagram-v2
    [*] --> Recorded : Write the change record
    Recorded --> Accepted : (decided by the Project Owner)
    Recorded --> Rejected : (decided by the Project Owner)
    Accepted --> Implemented : Mark implemented
    Implemented --> [*]
    Rejected --> [*]
```

- A rejected change stays recorded (business rule 5), so Rejected is a final state, not a deletion.
- The decision reaches the Developer (`ProjectOwner-->>Developer: Accept or reject`) but no message writes it to the change record. The parentheses make that visible; whether the model should gain a message such as `Record the decision` is a T09 question for the owner, not a change made here.

Check by hand: LC-1 to LC-4 pass. LC-5: both changing messages (`Write the change record`, `Mark implemented`) are covered. LC-6: both are messages to ChangeRecord in 01/06.

## 7. Decisions for the owner

1. **The section and the notation** (§1, §2): `## Lifecycles` after Entities; message text as the label; ` / ` for several; parentheses for transitions without a message; a "changes without a state change" line.
2. **R-008 and R-021**: a lifecycle lives only at the class's home; adding lifecycles changes nothing else in the file.
3. **The rule** (§3), listing 11 entities here, and recording a ruled-out entity in a `Without a lifecycle` table.
4. **The checks** (§4): four errors, four warnings; the supported subset.
5. **The skill** (§5): `edps-entity-lifecycle`, S45, three scripts.
