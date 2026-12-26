# 06 - Process, Change and Model Integration Boundary

**Level**: 1
**Parent Process**: [01 - EDPS Skill Development Process](../main.md)
**Last Updated**: 2026-12-13
**Status**: Draft
**Decomposed From**: `ChangeIntegration` (type: control)

**Browse**: [Map](../../../Model%20navigation/01/06/org-model-map.html) · [Navigator](../../../Model%20navigation/01/06/process-navigator.html)

## System Boundary

- **Boundary ID**: `BND-06-ChangeIntegration`
- **Boundary Type**: `software`
- **Rationale**: Declared by the project owner on 2026-12-13 (PRJ-10 M1, DD-006). The boundary is a group of AI agent skills: `SKILL.md` files, scripts and gates that the organization builds and runs. The Developer reaches it through the AI Assistant. No UI screens are expected, because the skills are used in conversation.
- **Hierarchy Path**: `06`
- **Parent Boundary ID**: `none (hierarchy root)`
- **Corresponds To Participant**: `ChangeIntegration` (control-type, decomposed per HV-1 in parent's collaboration.md)

## Navigation

**Breadcrumb**: [EDPS Skill Development Process](../main.md) › Process, Change and Model Integration Boundary

**Parent Process**: [01 - EDPS Skill Development Process](../main.md)

**Sub-Processes**: none

## Business Model Overview

Keeps the organization's models in step with its projects: records each change and traces its impact through the model hierarchy, plans how new processes and concepts fit the existing models, and applies the accepted changes to the org model. It is the only stage that writes to `OrgDocument/orgModel`.

**Skills**: edps-change-management, edps-change-impact-analysis, edps-process-merge, edps-process-findtopandupdate, edps-model-integration, edps-orgmodel-update.

## Requirements Source

The skills' own `SKILL.md` files in `.github/skills/` and the projects that built them: [PRJ-01](../../../projects/01%20-%20Building%20Skills/main.md) (change management, process merge, model integration, org model update), [PRJ-04](../../../projects/04%20-%20Building%20Skills%20Iteration%203/main.md) (change impact analysis). This folder was written by [PRJ-10 Building Skills Iteration 7](../../../projects/10%20-%20Building%20Skills%20Iteration%207/main.md) (task T05) from its [target structure](../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md).

## Process Scope

In scope: from a described change or a project's analysis to updated model documents. Out of scope: refreshing the metadata and the map afterwards, which [model 03](../../03/main.md) shows as a cycle and [05/01](../05/01/main.md) performs.

## Business Context

Changes arrive during a project (scope, requirements, feedback from prototypes) and at its end (new processes and concepts). Planning skills never edit the org model; `edps-orgmodel-update` applies only what the Project Owner has accepted. Incremental requirements from [02](../02/main.md) enter here as change records.

## Key Stakeholders

- **Developer**: Runs the iteration project and asks the AI Assistant for this work.
- **Project Owner**: Approves or rejects changes, through the Developer.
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
| `ChangeRecording` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `ImpactAnalysis` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `ProcessMergePlanning` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `TopRequirementsUpdate` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `IntegrationPlanning` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `OrgModelUpdate` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |

## Test Coverage
See [test-case-list.md](test-case-list.md); the files are in [test-cases/](test-cases/main.md).

## Folder Contents
- [`vocabulary.md`](vocabulary.md) — Terms used in this folder
