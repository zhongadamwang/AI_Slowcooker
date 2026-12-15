<!-- Identifier: D-08 -->

# 08 - Orchestration and Meta Boundary — Domain Model

**Hierarchy Level**: 1

ProjectRecord and AIAgentSkill are summaries of the classes in [model 01](../domain-model.md). SkillRegistry and ProjectState replace model 01's Skill Registry and Project Context participants, which had no class; model 01's SkillNavigator and SkillCreator skill classes are dropped (DD-002).

## Domain Class Diagram

```mermaid
classDiagram
    class SkillRegistry:::entity {
        +path: path
        +categories: list
        +skills: list
    }
    class ProjectRecord:::entity {
        +projectId: string
        +archetype: string
    }
    class ProjectState:::entity {
        +workflowArchetype: WorkflowArchetype
        +completedSkills: list
        +nextSkill: string
        +savedAt: datetime
    }
    class AIAgentSkill:::ai {
        +skillId: string
        +skillFile: path
        +gateFile: path
    }
    class WorkflowArchetype:::enum {
        <<enumeration>>
        STANDARD
        RAPID
        COMPLIANCE
    }
    SkillRegistry "1" --> "1..*" AIAgentSkill : lists
    ProjectState --> ProjectRecord : progress of
    ProjectState --> WorkflowArchetype : follows
    ProjectState --> AIAgentSkill : next to run

    classDef actor fill:#e1f5fe
    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

## Entities

| Class | What it is | Defined | Owner |
|---|---|---|---|
| SkillRegistry | The skill catalogue | here | SkillCreation |
| ProjectRecord | A project (summary) | [model 01](../domain-model.md) | SkillNavigation |
| ProjectState | A workflow's saved progress | here | WorkflowOrchestration |
| AIAgentSkill | One skill (summary) | [model 01](../domain-model.md) | SkillCreation |
| WorkflowArchetype | Standard, rapid or compliance workflow | here | WorkflowOrchestration |

## Relationships to Other Models

- SkillRegistry **lists** AIAgentSkill ([model 01](../domain-model.md)).
- ProjectState **records the progress of** ProjectRecord ([model 01](../domain-model.md)).

## Business Rules

1. A workflow stops at the first gate that fails.
2. Every skill has a completion gate and is listed in the catalogue.
3. A resumed workflow never re-runs a completed skill.
4. Recommendations say why, citing what the project already has.
