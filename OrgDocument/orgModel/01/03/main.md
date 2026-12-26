# 03 - Domain Analysis Boundary

**Level**: 1
**Parent Process**: [01 - EDPS Skill Development Process](../main.md)
**Last Updated**: 2026-12-13
**Status**: Draft
**Decomposed From**: `DomainAnalysis` (type: control)

**Browse**: [Map](../../../Model%20navigation/01/03/org-model-map.html) · [Navigator](../../../Model%20navigation/01/03/process-navigator.html)

## System Boundary

- **Boundary ID**: `BND-03-DomainAnalysis`
- **Boundary Type**: `software`
- **Rationale**: Declared by the project owner on 2026-12-13 (PRJ-10 M1, DD-006). The boundary is a group of AI agent skills: `SKILL.md` files, scripts and gates that the organization builds and runs. The Developer reaches it through the AI Assistant. No UI screens are expected, because the skills are used in conversation.
- **Hierarchy Path**: `03`
- **Parent Boundary ID**: `none (hierarchy root)`
- **Corresponds To Participant**: `DomainAnalysis` (control-type, decomposed per HV-1 in parent's collaboration.md)

## Navigation

**Breadcrumb**: [EDPS Skill Development Process](../main.md) › Domain Analysis Boundary

**Parent Process**: [01 - EDPS Skill Development Process](../main.md)

**Sub-Processes**: none

## Business Model Overview

Finds the domain concepts in a project's requirements and compares them with the organization's existing models: extracts entities, concepts, terms and relationships, aligns them with the org model, and proposes the concepts it is missing.

**Skills**: edps-domain-extractconcepts, edps-domain-alignentities, edps-domain-proposenewconcepts.

## Requirements Source

The skills' own `SKILL.md` files in `.github/skills/` and the projects that built them: [PRJ-01](../../../projects/01%20-%20Building%20Skills/main.md). This folder was written by [PRJ-10 Building Skills Iteration 7](../../../projects/10%20-%20Building%20Skills%20Iteration%207/main.md) (task T04) from its [target structure](../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md).

## Process Scope

In scope: from requirements to concepts, their alignment and proposals, in the project's Analysis folder. Out of scope: changing the org model, which [06](../06/main.md) does once proposals are accepted.

## Business Context

This stage reads the org model but never edits it, so many projects can analyse against it at once. Its outputs feed the diagrams in [05](../05/main.md) and the integration plans in [06](../06/main.md).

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
| `ConceptExtraction` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `EntityAlignment` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `ConceptProposal` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |

## Test Coverage
See [test-case-list.md](test-case-list.md); the files are in [test-cases/](test-cases/main.md).

## Folder Contents
- [`vocabulary.md`](vocabulary.md) — Terms used in this folder
