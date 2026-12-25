# 01 - Process Modeling and Hierarchy Boundary

**Level**: 2
**Parent Process**: [05 - Design and Visualization Boundary](../main.md)
**Last Updated**: 2026-12-13
**Status**: Draft
**Decomposed From**: `ProcessModeling` (type: control)

**Browse**: [Map](../../../../Model%20navigation/01/05/01/org-model-map.html) · [Navigator](../../../../Model%20navigation/01/05/01/process-navigator.html)

## System Boundary

- **Boundary ID**: `BND-05-01-ProcessModeling`
- **Boundary Type**: `software`
- **Rationale**: Declared by the project owner on 2026-12-13 (PRJ-10 M1, DD-006). The boundary is a group of AI agent skills: `SKILL.md` files, scripts and gates that the organization builds and runs. The Developer reaches it through the AI Assistant. No UI screens are expected, because the skills are used in conversation.
- **Hierarchy Path**: `05/01`
- **Parent Boundary ID**: `BND-05-DesignVisualization`
- **Corresponds To Participant**: `ProcessModeling` (control-type, decomposed per HV-1 in parent's collaboration.md)

## Navigation

**Breadcrumb**: [EDPS Skill Development Process](../../main.md) › [Design and Visualization Boundary](../main.md) › Process Modeling and Hierarchy Boundary

**Parent Process**: [05 - Design and Visualization Boundary](../main.md)

**Sub-Processes**: none

## Business Model Overview

Turns a project's domain concepts into the organization's process models: it draws the collaboration diagrams and checks their boundaries, decomposes control participants into sub-model folders, writes each level's documents, converts trees made with earlier skill versions, and builds the org model map that shows the result.

**Skills**: edps-diagram-generatecollaboration, edps-hierarchy-management, edps-documentation-automation, edps-migration-tools, edps-org-model-map.

## Requirements Source

The skills' own `SKILL.md` files in `.github/skills/` and the projects that built them: [PRJ-01](../../../../projects/01%20-%20Building%20Skills/main.md) (diagrams), [PRJ-04](../../../../projects/04%20-%20Building%20Skills%20Iteration%203/main.md) and [PRJ-05](../../../../projects/05%20-%20Building%20Skills%20Iteration%204/main.md) (boundaries, hierarchy, documentation, migration), [PRJ-08](../../../../projects/08%20-%20Building%20Network%20diagram%20graph/main.md) (org model map), [PRJ-09](../../../../projects/09%20-%20Building%20Skills%20Iteration%206/main.md) (number-only folder names). This folder was written by [PRJ-10 Building Skills Iteration 7](../../../../projects/10%20-%20Building%20Skills%20Iteration%207/main.md) (task T06) from its [target structure](../../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md).

## Process Scope

In scope: from a project's domain concepts to model folders with their documents and metadata, and the map built from them. Out of scope: use-case and UI models ([05/02](../02/main.md)), UI prototypes ([05/03](../03/main.md)), and checking the whole tree ([07 Compliance and Validation](../../07/main.md)), which calls the boundary rules owned here.

## Business Context

Every process model in `OrgDocument/orgModel` is made by these skills. The boundary rules VR-1 to VR-4 are defined and tested here; the Compliance and Validation stage reuses them.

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

None of the 5 controls is decomposed: each is a single skill (PRJ-10 DD-005), recorded as `leaf-by-decision`.

| Control | Sub-Process | Collaboration | Process Flow | Domain Model |
|---|---|---|---|---|
| `DiagramGeneration` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `HierarchyManagement` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `DocumentationAutomation` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `MigrationTools` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |
| `OrgModelMapBuild` | leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005) | | | |

## Test Coverage
See [test-case-list.md](test-case-list.md); the files are in [test-cases/](test-cases/main.md).

## Folder Contents
- [`vocabulary.md`](vocabulary.md) — Terms used in this folder
