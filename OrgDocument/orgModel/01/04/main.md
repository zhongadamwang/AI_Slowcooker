# 04 - Planning Boundary

**Level**: 1
**Parent Process**: [01 - EDPS Skill Development Process](../main.md)
**Last Updated**: 2026-12-13
**Status**: Draft
**Decomposed From**: `Planning` (type: control)

**Browse**: [Map](../../../Model%20navigation/01/04/org-model-map.html) · [Navigator](../../../Model%20navigation/01/04/process-navigator.html)

## System Boundary

- **Boundary ID**: `BND-04-Planning`
- **Boundary Type**: `software`
- **Rationale**: Declared by the project owner on 2026-12-13 (PRJ-10 M1, DD-006). The boundary is a group of AI agent skills: `SKILL.md` files, scripts and gates that the organization builds and runs. The Developer reaches it through the AI Assistant. No UI screens are expected, because the skills are used in conversation.
- **Hierarchy Path**: `04`
- **Parent Boundary ID**: `none (hierarchy root)`
- **Corresponds To Participant**: `Planning` (control-type, decomposed per HV-1 in parent's collaboration.md)

## Navigation

**Breadcrumb**: [EDPS Skill Development Process](../main.md) › Planning Boundary

**Parent Process**: [01 - EDPS Skill Development Process](../main.md)

**Sub-Processes**: none

## Business Model Overview

Plans the work of an iteration project: breaks the requirements into tasks with testable acceptance criteria, estimates each task's effort, and builds the schedule with its critical path, buffer and milestones. The project plan written from these outputs belongs to [01](../01/main.md).

**Skills**: edps-plan-derivetasks, edps-plan-estimateeffort, edps-plan-buildschedule.

## Requirements Source

The skills' own `SKILL.md` files in `.github/skills/` and the projects that built them: [PRJ-01](../../../projects/01%20-%20Building%20Skills/main.md). This folder was written by [PRJ-10 Building Skills Iteration 7](../../../projects/10%20-%20Building%20Skills%20Iteration%207/main.md) (task T04) from its [target structure](../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md).

## Process Scope

In scope: from requirements and goals to tasks, estimates and schedule. Out of scope: the project plan and progress tracking ([01](../01/main.md)) and approving the plan, which the Project Owner does at model 01's level.

## Business Context

Planning is evolutionary: when the work or the estimates change, the tasks, estimates and schedule are re-run rather than adjusted by hand (Adaptive Planning).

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
| `TaskDerivation` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `EffortEstimation` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `ScheduleBuilding` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |

## Test Coverage
See [test-case-list.md](test-case-list.md); the files are in [test-cases/](test-cases/main.md).

## Folder Contents
- [`vocabulary.md`](vocabulary.md) — Terms used in this folder
