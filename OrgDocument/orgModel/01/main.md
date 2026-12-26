<!-- Identifier: I-01 -->

# 01 - EDPS Skill Development Process

**Level**: 0  
**Parent Process**: Root  
**Archetype**: hierarchical  
**Last Updated**: 2026-12-13  
**Status**: Active  

**Browse**: [Map](../../Model%20navigation/01/org-model-map.html) · [Navigator](../../Model%20navigation/01/process-navigator.html)

## Business Model Overview

This model describes how the organization builds, tests and releases its AI agent skills: the EDPS (Evolutionary Development Process System) skill suite in `.github/skills`. The work is done in **iteration projects**. In each one the Project Owner asks for an improvement, and the Developer works with an AI Assistant that runs the skills. The project then moves through eight stages, one child model each: from setting up the project record and processing requirements, through domain analysis, planning, design and building the skill, to checking it, updating the organization's models and releasing.

Each stage is carried out by a group of skills from the skill catalogue. The artifacts the stages hand to each other, such as the requirements set, task breakdown, org model and check reports, are the entities of this model.

## Requirements Source

The iteration projects that built and changed the skill suite: [PRJ-01 Building Skills](../../projects/01%20-%20Building%20Skills/main.md), [PRJ-03](../../projects/03%20-%20Building%20Skills%20Iteration%202/main.md), [PRJ-04](../../projects/04%20-%20Building%20Skills%20Iteration%203/main.md), [PRJ-05](../../projects/05%20-%20Building%20Skills%20Iteration%204/main.md), [PRJ-07](../../projects/07%20-%20Building%20Skills%20Iteration%205/main.md) and [PRJ-09](../../projects/09%20-%20Building%20Skills%20Iteration%206/main.md). This version of the model comes from [PRJ-10 Building Skills Iteration 7](../../projects/10%20-%20Building%20Skills%20Iteration%207/main.md): its [accepted definition](../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Source%20Materials/well-developed-orgmodel.md) and [target structure](../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md).

## Process Scope

In scope: one iteration project from the owner's request to sign-off, at the level of its eight stages, and the artifacts passed between them. The detail of each stage is in its child model.

Out of scope: how people learn skills (removed by PRJ-10 decision D-1); how the org model itself is updated and viewed after a project, which is [model 03](../03/main.md); and the internals of each skill, which are in the skills' own `SKILL.md` files.

## Business Context

The organization develops its process skills in an evolutionary way: each iteration project improves the skill suite a little, and the result is checked and recorded before the next one starts. Skills run inside an AI coding assistant; the Developer gives requests in conversation and the assistant picks and runs the skills. Every project is recorded in `OrgDocument/projects`, and the organization's models in `OrgDocument/orgModel`.

## Key Stakeholders

- **Project Owner**: asks for improvements, approves plans and signs off releases. In solo mode the Project Owner and the Developer can be the same person.
- **Developer**: runs the iteration project with the AI Assistant.
- **AI Assistant**: the role through which the Developer reaches the skills (PRJ-10 DD-003).

## Process Flow
See [process.md](process.md) for the activity diagram.

## Collaborations
See [collaboration.md](collaboration.md) for the stages and the artifacts they exchange.

## Domain Model
See [domain-model.md](domain-model.md) for the artifacts shared across the stages.

## Sub-Processes

| Control | Sub-Process | Collaboration | Process Flow | Domain Model |
|---|---|---|---|---|
| `ProjectTracking` | [01 - Project Initialization and Tracking Boundary](01/main.md) | [diagram](01/collaboration.md) | [flow](01/process.md) | [model](01/domain-model.md) |
| `RequirementsProcessing` | [02 - Requirements Processing Boundary](02/main.md) | [diagram](02/collaboration.md) | [flow](02/process.md) | [model](02/domain-model.md) |
| `DomainAnalysis` | [03 - Domain Analysis Boundary](03/main.md) | [diagram](03/collaboration.md) | [flow](03/process.md) | [model](03/domain-model.md) |
| `Planning` | [04 - Planning Boundary](04/main.md) | [diagram](04/collaboration.md) | [flow](04/process.md) | [model](04/domain-model.md) |
| `DesignVisualization` | [05 - Design and Visualization Boundary](05/main.md) | [diagram](05/collaboration.md) | [flow](05/process.md) | [model](05/domain-model.md) |
| `ChangeIntegration` | [06 - Process, Change and Model Integration Boundary](06/main.md) | [diagram](06/collaboration.md) | [flow](06/process.md) | [model](06/domain-model.md) |
| `ComplianceValidation` | [07 - Compliance and Validation Boundary](07/main.md) | [diagram](07/collaboration.md) | [flow](07/process.md) | [model](07/domain-model.md) |
| `OrchestrationMeta` | [08 - Orchestration and Meta Boundary](08/main.md) | [diagram](08/collaboration.md) | [flow](08/process.md) | [model](08/domain-model.md) |

## Test Coverage
See [test-case-list.md](test-case-list.md); one test case per process step, in [test-cases/](test-cases/main.md).

## Folder Contents
- [`vocabulary.md`](vocabulary.md) — Terms used at this level
- [`hierarchy-metadata.json`](hierarchy-metadata.json) — Model tree metadata (schema 1.3), generated by `edps-hierarchy-management` build_metadata.py
- [`hierarchy-index.md`](hierarchy-index.md) — Generated index of this process and its sub-models
- `folder-creation.log` — Audit log of the sub-model folders created by decomposition

## Related Changes
- PROC-CHG-001, SCOPE-CHG-002 (2026-02-08), SKILL-CHG-004, PROC-CHG-005 (2026-02-17), INFO-CHG-006 (2026-02-18): change management, the skill navigator and incremental requirements added to the process ([PRJ-01 changes](../../projects/01%20-%20Building%20Skills/artifacts/Changes/))
- SKILL-CHG-007 (2026-02-24): GitHub integration skills
- SKILL-CHG-008, SKILL-CHG-009 (2026-03-14, 2026-03-15): diagram stereotypes and boundaries; hierarchy management, compliance, validation, impact analysis, documentation automation and migration skills
- PRJ-08 T05 (2026-12-10): hierarchy-metadata.json added
- PRJ-10 T03 (2026-12-13): model refocused on AI agent skill development. People-training content removed (D-1); renamed from "Skill Development Process"; eight stage children created. The previous content is in git commit `7b36885`, and where each part went is in the [PRJ-10 model inventory](../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/model-inventory.md).
