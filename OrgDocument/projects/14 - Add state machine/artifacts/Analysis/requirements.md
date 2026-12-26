# Requirements Analysis Report

**Project**: PRJ-14
**Source**: [state-machine-description.md](../Source%20Materials/state-machine-description.md), [open-question-answers.md](../Source%20Materials/open-question-answers.md)
**Generated**: 2026-12-25T00:00:00Z
**Total Requirements**: 21

R-001 to R-006 come from the owner's description and the scope chosen at intake. R-007 to R-021 come from the owner's answers to OQ-1 to OQ-4 (2026-12-25); R-008 and R-021 follow from OQ-1's answer (the lifecycle sits where the class is defined, in a section of its own) and are scored medium until the owner confirms them.

## Requirements

| ID | Section | Text | Tags | Confidence |
|----|---------|------|------|------------|
| R-001 | Problem | Today the orgModel describes each business entity by its properties, its relationships and the messages that read or change it, but not by the states it moves through. | assumption | high |
| R-002 | Lifecycles | Each business entity whose state changes shall have a lifecycle: a state machine of its states and the transitions between them. | functional | high |
| R-003 | Lifecycles | Lifecycles shall be built and checked by the skills, not only written by hand. | functional | high |
| R-004 | Lifecycles | The entities of this organization's orgModel (01, 02, 03 and the organization's master data) shall get their lifecycles within this project. | functional | medium |
| R-005 | Scope | Showing lifecycles on the Org Model Map or in the Process Navigator is out of scope for this project. | constraint | high |
| R-006 | Scope | States of processes or workflows themselves (for example a project's or a task's workflow as a process) are out of scope; only entity lifecycles are modelled. | constraint | high |
| R-007 | Where lifecycles live | An entity's lifecycle shall be a Mermaid stateDiagram-v2 block in a "## Lifecycles" section of the domain-model.md where the entity's class is defined. | functional | high |
| R-008 | Where lifecycles live | An entity used at a level other than its class's home shall use the lifecycle kept at the home; the lifecycle shall not be repeated at the levels that use it. | functional | medium |
| R-009 | Where lifecycles live | A lifecycle shall render as a diagram on GitHub, so it is readable beside the class diagram without other tools. | nonfunctional | medium |
| R-010 | Messages and transitions | A transition may name the message that causes it, by the message's text in a collaboration diagram. | functional | high |
| R-011 | Messages and transitions | A check shall warn when a message changes an entity (a deliverable verb such as Write, Update, Record or Create) and no transition of the entity's lifecycle matches it. | functional | high |
| R-012 | Messages and transitions | A check shall warn when a transition names a message that no collaboration diagram contains. | functional | high |
| R-013 | Messages and transitions | Mismatches between lifecycles and messages shall be warnings, not errors. | constraint | high |
| R-014 | Messages and transitions | The verbs that count as changing an entity shall be the same deliverable verbs the Process Navigator uses, including the organization's own override. | functional | medium |
| R-015 | Which entities | An entity shall need a lifecycle when its class has a status or state property, or when a message changes it; enumerations and reference data shall not. | functional | high |
| R-016 | Which entities | The skill shall propose which entities need a lifecycle and the owner shall confirm the list; an entity confirmed to need none shall not be flagged again. | functional | high |
| R-017 | Skills | A new skill shall propose lifecycles from the model: the entity's status or state property and its values, and the messages that change the entity. | functional | high |
| R-018 | Skills | The new skill shall check each lifecycle: well-formed Mermaid, one initial state, every state reachable from it, and the message checks of R-011 and R-012. | functional | high |
| R-019 | Skills | The skills that write domain models and collaboration diagrams (edps-documentation-automation, edps-orgmodel-update) shall keep an existing Lifecycles section and run the check after their changes. | functional | high |
| R-020 | Skills | The new skill shall be organization-generic, catalogued in the workflow orchestrator with a completion gate, and covered by the integration suite. | constraint | high |
| R-021 | Where lifecycles live | Adding lifecycles shall not change the rest of a domain-model.md: the class diagram, the Entities table and the other sections stay as they are. | constraint | medium |

## Current State

Measured on 2026-12-25 against this orgModel, for context; not requirements:

- 54 entity classes across the domain models, the organization's own included.
- 5 classes have a `status` or `state` property: ProjectRecord (organization master data), TaskFile and GitHubIssue (01/01), ChangeRecord (01/06), ProcessNode (01/05/01). Their values are free text (`string`), not enumerations.
- 119 messages in the collaboration diagrams go to an entity: 48 Read it, the rest mostly Write (49) and Update (5), with Record, Create, Store, Mark, Save and others once or twice each.
- No state diagram exists in any skill or model; Mermaid `stateDiagram-v2` renders on GitHub.

## Open Questions

All answered 2026-12-25 ([answers](../Source%20Materials/open-question-answers.md)).

| ID | Question | Answered by |
|---|---|---|
| OQ-1 | Where should an entity's lifecycle be written, and in what form: in its domain-model.md, a file of its own, or JSON data? | R-007, R-008, R-009, R-021 |
| OQ-2 | How should a lifecycle relate to the messages in the collaboration diagrams: linked and checked, a strict match, or not linked? | R-010, R-011, R-012, R-013, R-014 |
| OQ-3 | Which entities should get a lifecycle: those that change, every entity, or ones the owner chooses? | R-015, R-016 |
| OQ-4 | How should lifecycles be produced and kept up to date: a new skill plus the existing ones, the existing skills only, or by hand with a check? | R-017, R-018, R-019, R-020 |

## Glossary Suspects
- Lifecycle (state machine)
- State
- Transition
- Initial state
- Business entity
- Class home (the domain-model.md where a class is defined)
- Deliverable verb
- Organization master data
- Reference data
- Mermaid stateDiagram-v2
