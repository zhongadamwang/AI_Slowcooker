# 01 - Project Initialization and Tracking Boundary

**Level**: 1
**Parent Process**: [01 - EDPS Skill Development Process](../main.md)
**Last Updated**: 2026-12-13
**Status**: Draft
**Decomposed From**: `ProjectTracking` (type: control)

**Browse**: [Map](../../../Model%20navigation/01/01/org-model-map.html) · [Navigator](../../../Model%20navigation/01/01/process-navigator.html)

## System Boundary

- **Boundary ID**: `BND-01-ProjectTracking`
- **Boundary Type**: `software`
- **Rationale**: Declared by the project owner on 2026-12-13 (PRJ-10 M1, DD-006). The boundary is a group of AI agent skills: `SKILL.md` files, scripts and gates that the organization builds and runs. The Developer reaches it through the AI Assistant. No UI screens are expected, because the skills are used in conversation.
- **Hierarchy Path**: `01`
- **Parent Boundary ID**: `none (hierarchy root)`
- **Corresponds To Participant**: `ProjectTracking` (control-type, decomposed per HV-1 in parent's collaboration.md)

## Navigation

**Breadcrumb**: [EDPS Skill Development Process](../main.md) › Project Initialization and Tracking Boundary

**Parent Process**: [01 - EDPS Skill Development Process](../main.md)

**Sub-Processes**: none

## Business Model Overview

Starts each iteration project and keeps its record: creates the project folders and metadata, writes the project plan and the task tracking document and keeps them current, reports status to the Project Owner, and keeps task files and GitHub issues in step.

**Skills**: edps-project-document-management, edps-project-planning-tracking, edps-project-status-reporting, edps-github-issue-create-update, edps-github-issue-sync-status.

## Requirements Source

The skills' own `SKILL.md` files in `.github/skills/` and the projects that built them: [PRJ-01](../../../projects/01%20-%20Building%20Skills/main.md) (project documents, planning and tracking, status reports), [PRJ-02](../../../projects/02%20-%20Integration%20with%20GitHub/main.md) (GitHub issues), [PRJ-05](../../../projects/05%20-%20Building%20Skills%20Iteration%204/main.md) (collaboration mode). This folder was written by [PRJ-10 Building Skills Iteration 7](../../../projects/10%20-%20Building%20Skills%20Iteration%207/main.md) (task T04) from its [target structure](../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md).

## Process Scope

In scope: a project's record from its creation to its close, and its tasks on GitHub. Out of scope: deriving, estimating and scheduling the tasks ([04 Planning](../04/main.md)).

## Business Context

Every iteration project lives in `OrgDocument/projects/[NN] - [Name]/` and is listed in `projects.md`. Tasks can also be tracked as GitHub issues; GitHub is an external system reached through its REST API.

## Key Stakeholders

- **Developer**: Runs the iteration project and asks the AI Assistant for this work.
- **Project Owner**: Asks for the work and reads the status reports, through the Developer.
- **AI Assistant**: the role through which the Developer reaches the skills (PRJ-10 DD-003).

## Process Flow
See [process.md](process.md) for the activity diagram.

## Collaborations
See [collaboration.md](collaboration.md) for the participants and their messages.

## Domain Model
See [domain-model.md](domain-model.md) for the artifacts this process works with.

## Sub-Processes

None of the 5 controls is decomposed: each is a single skill (PRJ-10 DD-005), recorded as `leaf-by-decision`.

| Control | Sub-Process | Collaboration | Process Flow | Domain Model |
|---|---|---|---|---|
| `ProjectSetup` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `PlanningTracking` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `StatusReporting` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `IssueCreateUpdate` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `IssueSync` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |

## Test Coverage
See [test-case-list.md](test-case-list.md); the files are in [test-cases/](test-cases/main.md).

## Folder Contents
- [`vocabulary.md`](vocabulary.md) — Terms used in this folder
