<!-- Identifier: D-01 -->

# 01 - EDPS Skill Development Process — Domain Model

**Hierarchy Level**: 0

This process root defines no classes of its own. The artifacts that more than one stage uses (PRJ-10 DD-004) are **organization master data**, defined in the [organization's domain model](../domain-model.md) and referenced here by name; every stage references them the same way. Each stage's own artifacts are defined in its child model ([entity placement](../../../.github/skills/edps-hierarchy-management/references/entity-placement.md)).

## Domain Class Diagram

```mermaid
classDiagram
    class Developer:::actor {
        +role: string
        +startIteration()
        +requestApproval()
    }
    class ProjectOwner:::actor {
        +role: string
        +requestImprovement()
        +approvePlan()
        +signOff()
    }
    class AIAgentSkill:::ai
    class ProjectRecord:::entity
    class RequirementsSet:::entity
    class DomainConcepts:::entity
    class TaskBreakdown:::entity
    class OrgModel:::entity
    class SkillCategory:::enum
    ProjectOwner --> ProjectRecord : approves
    Developer --> ProjectRecord : works in

    classDef actor fill:#e1f5fe
    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

## Actors

- **Developer**: runs the iteration project through the AI Assistant.
- **Project Owner**: requests improvements, approves the plan, signs off.

## Entities

| Class | What it is | Where it lives | Owner |
|---|---|---|---|

None: the shared artifacts are organization master data (see above).

## Business Rules

1. Every iteration project has a project record before any analysis starts.
2. The Project Owner approves the plan before tasks start, and signs off before release. In solo mode the Developer may record this approval for themself.
3. An AI agent skill is released only when its gate passes and the suite's checks pass.
4. Every requirement, task and check traces back to the project record it belongs to.
5. Changes to the org model are made only through the Process, Change and Model Integration stage.
