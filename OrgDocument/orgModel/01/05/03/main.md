# 03 - UI Prototyping Boundary

**Level**: 2
**Parent Process**: [05 - Design and Visualization Boundary](../main.md)
**Last Updated**: 2026-12-13
**Status**: Draft
**Decomposed From**: `UIPrototyping` (type: control)

**Browse**: [Map](../../../../Model%20navigation/01/05/03/org-model-map.html) · [Navigator](../../../../Model%20navigation/01/05/03/process-navigator.html)

## System Boundary

- **Boundary ID**: `BND-05-03-UIPrototyping`
- **Boundary Type**: `software`
- **Rationale**: Declared by the project owner on 2026-12-13 (PRJ-10 M1, DD-006). The boundary is a group of AI agent skills: `SKILL.md` files, scripts and gates that the organization builds and runs. The Developer reaches it through the AI Assistant. The prototypes it makes are of other systems' screens; the skills themselves have no screens.
- **Hierarchy Path**: `05/03`
- **Parent Boundary ID**: `BND-05-DesignVisualization`
- **Corresponds To Participant**: `UIPrototyping` (control-type, decomposed per HV-1 in parent's collaboration.md)

## Navigation

**Breadcrumb**: [EDPS Skill Development Process](../../main.md) › [Design and Visualization Boundary](../main.md) › UI Prototyping Boundary

**Parent Process**: [05 - Design and Visualization Boundary](../main.md)

**Sub-Processes**: none

## Business Model Overview

Turns a software boundary's UI model into a connected, clickable prototype that stakeholders can discuss: the screen inventory, a layout spec and mockup per screen, the interaction flows, a design document, and the feedback from walkthroughs. This was model 02's subject before PRJ-10 (D-2).

**Skills**: edps-screen-generateinventory, edps-screen-generatelayout, edps-screen-generatemockup, edps-screen-generateflow, edps-screen-assembledocument, edps-screen-discussfeedback.

## Requirements Source

The skills' own `SKILL.md` files in `.github/skills/` and the projects that built them: [PRJ-06 Building UI Prototype skills](../../../../projects/06%20-%20Building%20UI%20Prototype%20skills/main.md). This folder was written by [PRJ-10 Building Skills Iteration 7](../../../../projects/10%20-%20Building%20Skills%20Iteration%207/main.md) (task T06) from its [target structure](../../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md).

## Process Scope

In scope: from a UI model to a reviewed prototype in the project's `artifacts/UI Prototype/` folder. Out of scope: the UI model itself ([05/02](../02/main.md)), building the real application, and any target framework.

## Business Context

Prototypes are standalone HTML, CSS and JavaScript so a stakeholder can open them without a build. The classes are defined in [model 02's domain model](../../../02/domain-model.md), which stays their home (PRJ-10 DD-001).

## Key Stakeholders

- **Developer**: Runs the iteration project and asks the AI Assistant for this work.
- **Project Owner**: Reviews the mockup and gives feedback through the Developer; role-played in solo mode.
- **AI Assistant**: the role through which the Developer reaches the skills (PRJ-10 DD-003).

## Process Flow
See [process.md](process.md) for the activity diagram.

## Collaborations
See [collaboration.md](collaboration.md) for the participants and their messages.

## Domain Model
See [domain-model.md](domain-model.md) for the artifacts this process works with.

## Sub-Processes

None of the 6 controls is decomposed: each is a single skill (PRJ-10 DD-005), recorded as `leaf-by-decision`.

| Control | Sub-Process | Collaboration | Process Flow | Domain Model |
|---|---|---|---|---|
| `InventoryGeneration` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `LayoutGeneration` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `MockupGeneration` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `FlowGeneration` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `DocumentAssembly` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `FeedbackDiscussion` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |

## Test Coverage
See [test-case-list.md](test-case-list.md); the files are in [test-cases/](test-cases/main.md).

## Folder Contents
- [`vocabulary.md`](vocabulary.md) — Terms used in this folder
