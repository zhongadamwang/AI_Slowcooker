# 08 - Orchestration and Meta Boundary

**Level**: 1
**Parent Process**: [01 - EDPS Skill Development Process](../main.md)
**Last Updated**: 2026-12-13
**Status**: Draft
**Decomposed From**: `OrchestrationMeta` (type: control)

**Browse**: [Map](../../../Model%20navigation/01/08/org-model-map.html) · [Navigator](../../../Model%20navigation/01/08/process-navigator.html)

## System Boundary

- **Boundary ID**: `BND-08-OrchestrationMeta`
- **Boundary Type**: `software`
- **Rationale**: Declared by the project owner on 2026-12-13 (PRJ-10 M1, DD-006). The boundary is a group of AI agent skills: `SKILL.md` files, scripts and gates that the organization builds and runs. The Developer reaches it through the AI Assistant. No UI screens are expected, because the skills are used in conversation.
- **Hierarchy Path**: `08`
- **Parent Boundary ID**: `none (hierarchy root)`
- **Corresponds To Participant**: `OrchestrationMeta` (control-type, decomposed per HV-1 in parent's collaboration.md)

## Navigation

**Breadcrumb**: [EDPS Skill Development Process](../main.md) › Orchestration and Meta Boundary

**Parent Process**: [01 - EDPS Skill Development Process](../main.md)

**Sub-Processes**: none

## Business Model Overview

Works on the skill suite itself: recommends which skills fit a request and what to do next, runs multi-skill workflows across sessions with their gates, and creates new skills.

**Skills**: edps-workflow-orchestrator, edps-skill-navigator, skill-creator.

## Requirements Source

The skills' own `SKILL.md` files in `.github/skills/` and the projects that built them: [PRJ-01](../../../projects/01%20-%20Building%20Skills/main.md) (skill navigator), [PRJ-03](../../../projects/03%20-%20Building%20Skills%20Iteration%202/main.md) and [PRJ-05](../../../projects/05%20-%20Building%20Skills%20Iteration%204/main.md) (workflow orchestrator, gates). This folder was written by [PRJ-10 Building Skills Iteration 7](../../../projects/10%20-%20Building%20Skills%20Iteration%207/main.md) (task T05) from its [target structure](../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md).

## Process Scope

In scope: choosing and sequencing skills, keeping a workflow's state, and creating or changing skills. Out of scope: what each skill does, which its own stage models.

## Business Context

The skill catalogue in `.github/skills/README.md` is the registry the navigator and orchestrator read. Every skill has a completion gate, run with `run_gate.py`, which the orchestrator checks before moving on.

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
| `SkillNavigation` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `WorkflowOrchestration` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `SkillCreation` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |

## Test Coverage
See [test-case-list.md](test-case-list.md); the files are in [test-cases/](test-cases/main.md).

## Folder Contents
- [`vocabulary.md`](vocabulary.md) — Terms used in this folder
