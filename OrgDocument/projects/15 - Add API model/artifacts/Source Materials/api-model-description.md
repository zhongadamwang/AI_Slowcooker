# Add API Model — Owner's Description

**Project**: PRJ-15 Add API model
**From**: Project owner, in conversation
**Date**: 2026-12-26
**Status**: Original source; kept unchanged. Requirements derived from it are in the Analysis folder.

## 1. Description (verbatim)

> I have a question regarding the boundary interface. If a boundary is a software type for human use, UI model will be created to define user interface. However, if a software only provides API for other system use, how the interface is modeled?

Asked how an API-only boundary is modelled today, and offered a new project for an API model, the owner answered:

> yes, start a new project and draft a requirement

## 2. The answer the owner was given (2026-12-26)

- An API-only software boundary has no model of its own for its interface. It gets the same models as any boundary:
  - **Collaboration diagram**: a `boundary` participant (for example "Order API") is the entry point; each message from an outside system into it is in effect an operation (VR-1: all outside requests enter through it).
  - **Use-case model**: the calling system is an actor with `actor_kind: external-system` and `interaction: automated`; each use case has a script (trigger, preconditions, steps, exceptions, postconditions).
  - **Domain model**: the entities that requests and responses carry.
  - **UI model**: `edps-ui-generatemodel` runs, because the boundary is software, but writes an empty model with a `generation_note` saying no human actor uses it.
- What is missing: nothing describes the interface as a contract (operations, inputs and outputs, errors, versioning, authentication, and how each operation maps to use cases and entities), and nothing checks that the diagram's messages, the use cases and the domain classes agree on it.
- Proposed: an **API model** beside the UI model for software boundaries used by other systems: each operation with its use case, the entities it reads and changes, its request and response data and errors, checked against the collaboration messages, optionally exported as OpenAPI.

## 3. Intake decisions (2026-12-26)

- **Name**: "Add API model", given by the developer when starting the project; the owner may rename it.
- **Branch**: `iteration-10`, created from `main` at d100bd0 after PR #9 was merged.
- **Project structure**: flat (no orgModel process of its own), as for PRJ-13 and PRJ-14; the work changes the skills.
- **Collaboration mode**: solo, as for PRJ-13 and PRJ-14.
