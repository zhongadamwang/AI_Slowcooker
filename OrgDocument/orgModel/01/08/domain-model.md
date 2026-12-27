<!-- Identifier: D-08 -->

# 08 - Orchestration and Meta Boundary — Domain Model

**Hierarchy Level**: 1

ProjectRecord and AIAgentSkill are organization master data, defined in [the organization's domain model](../../domain-model.md) and referenced here by name. SkillRegistry and ProjectState replace model 01's Skill Registry and Project Context participants, which had no class; model 01's SkillNavigator and SkillCreator skill classes are dropped (DD-002).

## Domain Class Diagram

```mermaid
classDiagram
    class SkillRegistry:::entity {
        +path: path
        +categories: list
        +skills: list
    }
    class ProjectRecord:::entity
    class ProjectState:::entity {
        +workflowArchetype: WorkflowArchetype
        +completedSkills: list
        +nextSkill: string
        +savedAt: datetime
    }
    class AIAgentSkill:::ai
    class WorkflowArchetype:::enum {
        <<enumeration>>
        STANDARD
        RAPID
        COMPLIANCE
    }
    SkillRegistry "1" --> "1..*" AIAgentSkill : lists
    ProjectState --> ProjectRecord : progress of
    ProjectState --> AIAgentSkill : next to run
    ProjectState --> WorkflowArchetype : follows

    classDef actor fill:#e1f5fe
    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

## Entities

| Class | What it is | Defined | Owner |
|---|---|---|---|
| SkillRegistry | The skill catalogue | here | SkillCreation |
| ProjectState | A workflow's saved progress | here | WorkflowOrchestration |
| WorkflowArchetype | Standard, rapid or compliance workflow | here | WorkflowOrchestration |

## Lifecycles

### Without a lifecycle

| Class | Reason |
|---|---|
| ProjectState | Workflow progress: a process's state, not a business entity's |
| SkillRegistry | A catalogue that only grows as skills are added |

## Relationships to Other Models

- SkillRegistry **lists** AIAgentSkill ([the organization's domain model](../../domain-model.md)).
- ProjectState **records the progress of** ProjectRecord ([the organization's domain model](../../domain-model.md)).

## Business Rules

1. A workflow stops at the first gate that fails.
2. Every skill has a completion gate and is listed in the catalogue.
3. A resumed workflow never re-runs a completed skill.
4. Recommendations say why, citing what the project already has.
