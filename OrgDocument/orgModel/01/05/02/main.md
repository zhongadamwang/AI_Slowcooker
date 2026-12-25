# 02 - Use-Case and UI Models Boundary

**Level**: 2
**Parent Process**: [05 - Design and Visualization Boundary](../main.md)
**Last Updated**: 2026-12-13
**Status**: Draft
**Decomposed From**: `UseCaseUIModeling` (type: control)

**Browse**: [Map](../../../../Model%20navigation/01/05/02/org-model-map.html) · [Navigator](../../../../Model%20navigation/01/05/02/process-navigator.html)

## System Boundary

- **Boundary ID**: `BND-05-02-UseCaseUIModeling`
- **Boundary Type**: `software`
- **Rationale**: Declared by the project owner on 2026-12-13 (PRJ-10 M1, DD-006). The boundary is a group of AI agent skills: `SKILL.md` files, scripts and gates that the organization builds and runs. The Developer reaches it through the AI Assistant. No UI screens are expected, because the skills are used in conversation.
- **Hierarchy Path**: `05/02`
- **Parent Boundary ID**: `BND-05-DesignVisualization`
- **Corresponds To Participant**: `UseCaseUIModeling` (control-type, decomposed per HV-1 in parent's collaboration.md)

## Navigation

**Breadcrumb**: [EDPS Skill Development Process](../../main.md) › [Design and Visualization Boundary](../main.md) › Use-Case and UI Models Boundary

**Parent Process**: [05 - Design and Visualization Boundary](../main.md)

**Sub-Processes**: none

## Business Model Overview

For each system boundary in a model, writes its use-case model and, for software boundaries, its UI model, then checks that the domain, use-case and UI models agree. The UI model is what the UI prototyping skills ([05/03](../03/main.md)) start from.

**Skills**: edps-usecase-generatemodel, edps-ui-generatemodel, edps-model-validatealignment.

## Requirements Source

The skills' own `SKILL.md` files in `.github/skills/` and the projects that built them: [PRJ-06](../../../../projects/06%20-%20Building%20UI%20Prototype%20skills/main.md) (UI model), [PRJ-07](../../../../projects/07%20-%20Building%20Skills%20Iteration%205/main.md) (use-case model, alignment contract). This folder was written by [PRJ-10 Building Skills Iteration 7](../../../../projects/10%20-%20Building%20Skills%20Iteration%207/main.md) (task T06) from its [target structure](../../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md).

## Process Scope

In scope: one boundary at a time, from its declared boundary type to aligned use-case and UI models. Out of scope: drawing the boundary's diagrams ([05/01](../01/main.md)) and building screens ([05/03](../03/main.md)).

## Business Context

The cross-model alignment contract in `edps-model-validatealignment` defines how these models refer to each other. The UI model classes (UIModel, UIModelEntry, Aggregation) are defined in [model 02's domain model](../../../02/domain-model.md), which the skills read; this folder refers to them (PRJ-10 DD-001).

## Key Stakeholders

- **Developer**: Runs the iteration project and asks the AI Assistant for this work.
- **AI Assistant**: the role through which the Developer reaches the skills (PRJ-10 DD-003).

## Process Flow
See [process.md](process.md) for the activity diagram.

## Collaborations
See [collaboration.md](collaboration.md) for the participants and their messages.

## Domain Model
See [domain-model.md](domain-model.md) for the artifacts this process works with.

## Sub-Processes

None of the 3 controls is decomposed: each is a single skill (PRJ-10 DD-005), recorded as `leaf-by-decision`.

| Control | Sub-Process | Collaboration | Process Flow | Domain Model |
|---|---|---|---|---|
| `UseCaseModeling` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `UIModeling` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `AlignmentValidation` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |

## Test Coverage
See [test-case-list.md](test-case-list.md); the files are in [test-cases/](test-cases/main.md).

## Folder Contents
- [`vocabulary.md`](vocabulary.md) — Terms used in this folder
