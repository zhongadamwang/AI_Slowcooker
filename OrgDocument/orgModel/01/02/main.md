# 02 - Requirements Processing Boundary

**Level**: 1
**Parent Process**: [01 - EDPS Skill Development Process](../main.md)
**Last Updated**: 2026-12-13
**Status**: Draft
**Decomposed From**: `RequirementsProcessing` (type: control)

**Browse**: [Map](../../../Model%20navigation/01/02/org-model-map.html) · [Navigator](../../../Model%20navigation/01/02/process-navigator.html)

## System Boundary

- **Boundary ID**: `BND-02-RequirementsProcessing`
- **Boundary Type**: `software`
- **Rationale**: Declared by the project owner on 2026-12-13 (PRJ-10 M1, DD-006). The boundary is a group of AI agent skills: `SKILL.md` files, scripts and gates that the organization builds and runs. The Developer reaches it through the AI Assistant. No UI screens are expected, because the skills are used in conversation.
- **Hierarchy Path**: `02`
- **Parent Boundary ID**: `none (hierarchy root)`
- **Corresponds To Participant**: `RequirementsProcessing` (control-type, decomposed per HV-1 in parent's collaboration.md)

## Navigation

**Breadcrumb**: [EDPS Skill Development Process](../main.md) › Requirements Processing Boundary

**Parent Process**: [01 - EDPS Skill Development Process](../main.md)

**Sub-Processes**: none

## Business Model Overview

Turns the project's source material into numbered, traceable requirements and goals: cleans sources of implementation detail, ingests them into atomic requirements, merges overlapping sources, extracts goals, analyses the requirements along six dimensions, and finds the minimum viable scope.

**Skills**: edps-requirements-sanitize, edps-requirements-ingest, edps-requirements-merge, edps-goals-extract, edps-process-w5h, edps-process-scopemin.

## Requirements Source

The skills' own `SKILL.md` files in `.github/skills/` and the projects that built them: [PRJ-01](../../../projects/01%20-%20Building%20Skills/main.md) (ingest, goals, W5H, scope, incremental requirements), [PRJ-03](../../../projects/03%20-%20Building%20Skills%20Iteration%202/main.md) (merge), [PRJ-05](../../../projects/05%20-%20Building%20Skills%20Iteration%204/main.md) (sanitize). This folder was written by [PRJ-10 Building Skills Iteration 7](../../../projects/10%20-%20Building%20Skills%20Iteration%207/main.md) (task T04) from its [target structure](../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md).

## Process Scope

In scope: from source documents to `requirements`, `goals`, `w5h-analysis` and `scope-analysis` in the project's Analysis folder. Out of scope: changes to requirements after they are agreed, which go through [06](../06/main.md) (change management).

## Business Context

The requirement ids assigned here are the traceability anchor for everything after: tasks, concepts, models and tests cite them. Requirements come from people and documents outside the project, the Requirement Source, who reach the work through the Developer.

## Key Stakeholders

- **Developer**: Runs the iteration project and asks the AI Assistant for this work.
- **Requirement Source**: A stakeholder or document that supplies requirements, through the Developer.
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
| `Sanitize` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `Ingest` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `Merge` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `GoalsExtraction` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `W5HAnalysisStep` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `ScopeMinimization` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |

## Test Coverage
See [test-case-list.md](test-case-list.md); the files are in [test-cases/](test-cases/main.md).

## Folder Contents
- [`vocabulary.md`](vocabulary.md) — Terms used in this folder
