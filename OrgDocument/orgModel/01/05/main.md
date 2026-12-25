# 05 - Design and Visualization Boundary

**Level**: 1
**Parent Process**: [01 - EDPS Skill Development Process](../main.md)
**Last Updated**: 2026-12-13
**Status**: Draft
**Decomposed From**: `DesignVisualization` (type: control)

**Browse**: [Map](../../../Model%20navigation/01/05/org-model-map.html) · [Navigator](../../../Model%20navigation/01/05/process-navigator.html)

## System Boundary

- **Boundary ID**: `BND-05-DesignVisualization`
- **Boundary Type**: `software`
- **Rationale**: Declared by the project owner on 2026-12-13 (PRJ-10 M1, DD-006). The boundary is a group of AI agent skills: `SKILL.md` files, scripts and gates that the organization builds and runs. The Developer reaches it through the AI Assistant. No UI screens are expected, because the skills are used in conversation.
- **Hierarchy Path**: `05`
- **Parent Boundary ID**: `none (hierarchy root)`
- **Corresponds To Participant**: `DesignVisualization` (control-type, decomposed per HV-1 in parent's collaboration.md)

## Navigation

**Breadcrumb**: [EDPS Skill Development Process](../main.md) › Design and Visualization Boundary

**Parent Process**: [01 - EDPS Skill Development Process](../main.md)

**Sub-Processes**: [01 - Process Modeling and Hierarchy Boundary](01/main.md), [02 - Use-Case and UI Models Boundary](02/main.md), [03 - UI Prototyping Boundary](03/main.md)

## Business Model Overview

Designs what an iteration project builds and shows it: process models and their hierarchy, use-case and UI models for each system boundary, and clickable UI prototypes. Its fifteen skills fall into three groups, each a child model.

**Skills**: the five process-modeling skills, the three use-case and UI model skills, and the six screen-* skills (see the children).

## Requirements Source

The skills' own `SKILL.md` files in `.github/skills/` and the projects that built them: [PRJ-01](../../../projects/01%20-%20Building%20Skills/main.md), [PRJ-04](../../../projects/04%20-%20Building%20Skills%20Iteration%203/main.md), [PRJ-05](../../../projects/05%20-%20Building%20Skills%20Iteration%204/main.md), [PRJ-06](../../../projects/06%20-%20Building%20UI%20Prototype%20skills/main.md), [PRJ-07](../../../projects/07%20-%20Building%20Skills%20Iteration%205/main.md), [PRJ-08](../../../projects/08%20-%20Building%20Network%20diagram%20graph/main.md) and [PRJ-09](../../../projects/09%20-%20Building%20Skills%20Iteration%206/main.md). This folder was written by [PRJ-10 Building Skills Iteration 7](../../../projects/10%20-%20Building%20Skills%20Iteration%207/main.md) (task T06) from its [target structure](../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md).

## Process Scope

In scope: from a project's requirements and domain concepts to models, aligned boundary models and reviewed prototypes. Out of scope: applying accepted changes to the organization's models ([06](../06/main.md)) and checking the whole tree ([07](../07/main.md)).

## Business Context

Model 02, UI Prototype Skill Development Process, was merged into this stage by PRJ-10 (decision D-2). Model 02 keeps the UI model classes that the skills read (DD-001).

## Key Stakeholders

- **Developer**: Runs the iteration project and asks the AI Assistant for this work.
- **Project Owner**: Reviews the prototype through the Developer.
- **AI Assistant**: the role through which the Developer reaches the skills (PRJ-10 DD-003).

## Process Flow
See [process.md](process.md) for the activity diagram.

## Collaborations
See [collaboration.md](collaboration.md) for the participants and their messages.

## Domain Model
See [domain-model.md](domain-model.md) for the artifacts this process works with.

## Sub-Processes

The depth rule (PRJ-10 DD-005) applies: this stage has fifteen skills, more than seven, so it is split into three children by kind of work. Each child has seven or fewer skills and is not split again.

| Control | Sub-Process | Collaboration | Process Flow | Domain Model |
|---|---|---|---|---|
| `ProcessModeling` | [01 - Process Modeling and Hierarchy Boundary](01/main.md) | [diagram](01/collaboration.md) | [flow](01/process.md) | [model](01/domain-model.md) |
| `UseCaseUIModeling` | [02 - Use-Case and UI Models Boundary](02/main.md) | [diagram](02/collaboration.md) | [flow](02/process.md) | [model](02/domain-model.md) |
| `UIPrototyping` | [03 - UI Prototyping Boundary](03/main.md) | [diagram](03/collaboration.md) | [flow](03/process.md) | [model](03/domain-model.md) |

## Test Coverage
See [test-case-list.md](test-case-list.md); the files are in [test-cases/](test-cases/main.md).

## Folder Contents
- [`vocabulary.md`](vocabulary.md) — Terms used in this folder
- `folder-creation.log` — Audit log of the sub-model folders created by decomposition
