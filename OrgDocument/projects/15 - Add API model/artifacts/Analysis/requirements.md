# Requirements Analysis Report

**Project**: PRJ-15
**Source**: [api-model-description.md](../Source%20Materials/api-model-description.md), [open-question-answers.md](../Source%20Materials/open-question-answers.md)
**Generated**: 2026-12-26T00:00:00Z
**Total Requirements**: 20
**Status**: Approved by the owner 2026-12-26

R-001 to R-013 come from the owner's question and the proposal they accepted; R-014 to R-020 from the owner's answers to OQ-1 to OQ-5 (2026-12-26). R-005, R-013 and R-018 were inferred and confirmed when the owner approved the requirements.

## Requirements

| ID | Section | Text | Tags | Confidence |
|----|---------|------|------|------------|
| R-001 | Problem | Today a software boundary used by people gets a UI model, but a software boundary used only by other systems gets an empty UI model, and nothing describes its interface as a contract. | assumption | high |
| R-002 | API model | A software boundary that other systems use shall have an API model: the operations it offers them. | functional | high |
| R-003 | API model | Each operation shall name the use case it serves and the domain entities it reads and changes. | functional | high |
| R-004 | API model | Each operation shall describe its request and response data in terms of the boundary's domain classes, and the errors it can return. | functional | high |
| R-005 | API model | A boundary used by both people and other systems shall have both a UI model and an API model. | functional | high |
| R-006 | API model | The UI model of a boundary used only by other systems shall stay an explained empty model, as today. | constraint | high |
| R-007 | Which boundaries | Whether a boundary needs an API model shall be decided from its use-case model's actors (actor_kind external-system, interaction automated), which edps-usecase-generatemodel already records. | functional | high |
| R-008 | Checks | The API model shall be checked against the collaboration diagram: each message from an outside actor into the boundary's entry participant shall match an operation, and each operation a message. | functional | high |
| R-009 | Checks | The API model shall be checked against the use-case and domain models: each operation's use case and entities shall exist. | functional | high |
| R-010 | Skills | API models shall be generated and checked by the skills, not only written by hand. | functional | high |
| R-011 | Skills | The new skill shall be organization-generic, catalogued in the workflow orchestrator with a completion gate, and covered by the integration suite. | constraint | high |
| R-012 | Scope | Adding the API model shall not change the shape of the existing collaboration, use-case, domain and UI models. | constraint | high |
| R-013 | Scope | Generating server or client code, and calling a live API, are out of scope. | constraint | high |
| R-014 | Where the model lives | A boundary's API model shall be written as api-model.md (for readers) and api-model.json (for the checks) in the boundary's folder, beside ui-model.md and ui-model.json. | functional | high |
| R-015 | Which boundaries | APIs a boundary calls (for example the GitHub REST API in 01/01) shall not get an API model; they stay boundary participants in the collaboration diagram. | constraint | high |
| R-016 | Scope | Authentication, versioning and an OpenAPI export are out of scope. | constraint | high |
| R-017 | Checks | The API model checks shall be part of edps-model-validatealignment: a mismatch with the collaboration messages, use cases or domain entities shall fail the alignment round, as a UI model mismatch does. | functional | high |
| R-018 | Checks | A boundary that needs an API model and has none shall fail the alignment round as a missing applicable model; a boundary that needs none shall not be asked for one. | functional | high |
| R-019 | Skills | A new skill, edps-api-generatemodel, shall generate and revise API models after edps-usecase-generatemodel, keeping operation IDs stable on revision; edps-ui-generatemodel shall stay as it is. | functional | high |
| R-020 | Proof | The API model shall be proved on a generic worked example: an API-only boundary added to the skills' three-level worked example and alignment fixtures. This organization's orgModel shall not change. | functional | high |

## Current State

Measured on 2026-12-26 against this orgModel and the skills, for context; not requirements:

- 11 boundaries declare `boundary_type`, all `software`: groups of AI agent skills the Developer reaches through the AI Assistant, with no screens expected. None is used by another system, so **no boundary here offers an API**.
- No `use-case-model` or `ui-model` files exist in the orgModel yet; the skills' worked examples and fixtures (`software-boundary-no-ui-required`, a "Nightly Scheduler" external-system actor) show the API-only case.
- One API appears in the diagrams, as an API the organization **calls**: "GitHub REST API", a `boundary` participant in 01/01 (`Create or update issues`, `Read issue states`).
- `edps-usecase-generatemodel` records `actor_kind` (human, organization, external-system, internal-role) and `interaction` (direct, automated) for every actor; `edps-ui-generatemodel` writes an explained empty UI model where no human uses the boundary.
- `edps-diagram-generatecollaboration` names "UI, API, gateway" as typical `boundary` participants; VR-1 requires one external interface per boundary.

## Open Questions

All answered 2026-12-26 ([answers](../Source%20Materials/open-question-answers.md)).

| ID | Question | Answered by |
|---|---|---|
| OQ-1 | Where should the API model live and in what form: api-model.md/.json beside the UI model, a section of the collaboration or domain model, or an OpenAPI file? | R-014 |
| OQ-2 | Which boundaries get an API model: those with external-system actors only, those also used by an internal role through a script or agent, or ones the owner chooses? And should an API the boundary calls (like the GitHub REST API in 01/01) be modelled too, or only APIs it offers? | R-007, R-015 |
| OQ-3 | How much detail per operation: use case and entities only; plus request, response and errors; or a full contract with authentication, versioning and an OpenAPI export? | R-004, R-016 |
| OQ-4 | How strict should the checks be: warnings, as for lifecycles; errors that fail the alignment round (edps-model-validatealignment), as for the UI model; or no check against the diagrams? | R-008, R-009, R-017, R-018 |
| OQ-5 | How should it be produced: a new skill, an extension of edps-ui-generatemodel (one 'interface model' for screens and APIs), or by hand with a check? And since no boundary in this orgModel offers an API, should the project add a worked example, or model one of this organization's boundaries? | R-011, R-012, R-019, R-020 |

## Glossary Suspects
- API model
- Operation
- Software boundary
- Boundary entry participant
- External-system actor
- Automated interaction
- UI model (UIModel, UIModelEntry)
- Use-case script
- Interface contract
- OpenAPI
