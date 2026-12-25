# 07 - Compliance and Validation Boundary

**Level**: 1
**Parent Process**: [01 - EDPS Skill Development Process](../main.md)
**Last Updated**: 2026-12-13
**Status**: Draft
**Decomposed From**: `ComplianceValidation` (type: control)

**Browse**: [Map](../../../Model%20navigation/01/07/org-model-map.html) · [Navigator](../../../Model%20navigation/01/07/process-navigator.html)

## System Boundary

- **Boundary ID**: `BND-07-ComplianceValidation`
- **Boundary Type**: `software`
- **Rationale**: Declared by the project owner on 2026-12-13 (PRJ-10 M1, DD-006). The boundary is a group of AI agent skills: `SKILL.md` files, scripts and gates that the organization builds and runs. The Developer reaches it through the AI Assistant. No UI screens are expected, because the skills are used in conversation.
- **Hierarchy Path**: `07`
- **Parent Boundary ID**: `none (hierarchy root)`
- **Corresponds To Participant**: `ComplianceValidation` (control-type, decomposed per HV-1 in parent's collaboration.md)

## Navigation

**Breadcrumb**: [EDPS Skill Development Process](../main.md) › Compliance and Validation Boundary

**Parent Process**: [01 - EDPS Skill Development Process](../main.md)

**Sub-Processes**: none

## Business Model Overview

Checks the work before it is released: validates the structure of the model hierarchy, scores the models' compliance with the EDPS method, and runs the skill suite's own tests and gates.

**Skills**: edps-hierarchy-validation, edps-compliance, edps-integration-testing.

## Requirements Source

The skills' own `SKILL.md` files in `.github/skills/` and the projects that built them: [PRJ-04](../../../projects/04%20-%20Building%20Skills%20Iteration%203/main.md) (hierarchy validation, EDPS compliance), [PRJ-05](../../../projects/05%20-%20Building%20Skills%20Iteration%204/main.md) (integration testing). This folder was written by [PRJ-10 Building Skills Iteration 7](../../../projects/10%20-%20Building%20Skills%20Iteration%207/main.md) (task T05) from its [target structure](../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md).

## Process Scope

In scope: checking the model tree and the skill suite and reporting the results. Out of scope: the boundary rules VR-1 to VR-4 themselves, which [05/01](../05/01/main.md) owns and tests; this stage only calls them (PRJ-10 finding F-6). Each skill's own completion gate is run by the stage that uses the skill.

## Business Context

A release needs the suite to pass and the models to be valid. EDPS compliance has three groups: A (boundaries, delegated to `edps-diagram-generatecollaboration`), B (hierarchy, using `edps-hierarchy-validation`) and C (evolutionary practice).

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
| `HierarchyValidationCheck` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `ComplianceCheck` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `SuiteTesting` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |

## Test Coverage
See [test-case-list.md](test-case-list.md); the files are in [test-cases/](test-cases/main.md).

## Folder Contents
- [`vocabulary.md`](vocabulary.md) — Terms used in this folder
