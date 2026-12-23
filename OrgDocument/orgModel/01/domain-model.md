<!-- Identifier: D-01 -->

# 01 - EDPS Skill Development Process — Domain Model

**Hierarchy Level**: 0

The classes defined at this level are **organization master data**: the artifacts that set up the process's fundamental concepts and that more than one stage uses (PRJ-10 DD-004). The organization owns them, and any model at any level references them directly and states its own relationships to them. Each stage's own artifacts are defined in its child model ([entity placement](../../../.github/skills/hierarchy-management/references/entity-placement.md), 2026-12-23). Each entity participant has a class with the same name (DD-002).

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
    class AIAgentSkill:::ai {
        +skillId: string
        +name: string
        +category: SkillCategory
        +skillFile: path
        +gateFile: path
        +scripts: list
        +runGate()
    }
    class ProjectRecord:::entity {
        +projectId: string
        +name: string
        +archetype: string
        +collaborationMode: string
        +status: string
        +projectPlan: path
        +taskTracking: path
    }
    class RequirementsSet:::entity {
        +requirements: list
        +goals: list
        +successCriteria: list
        +sourceFiles: list
        +glossarySuspects: list
    }
    class DomainConcepts:::entity {
        +entities: list
        +concepts: list
        +terminology: list
        +alignment: path
        +relationships: list
    }
    class TaskBreakdown:::entity {
        +tasks: list
        +estimates: path
        +schedule: path
        +criticalPath: list
        +milestones: list
        +dependencies: list
        +phases: list
    }
    class OrgModel:::entity {
        +rootPath: path
        +processes: list
        +hierarchyIndex: path
    }
    class SkillCategory:::enum {
        <<enumeration>>
        ProjectInitialization
        RequirementsProcessing
        DomainAnalysis
        Planning
        DesignVisualization
        ProcessChangeManagement
        ModelIntegration
        ComplianceValidation
        ExternalIntegration
        OrchestrationMeta
    }
    ProjectOwner --> ProjectRecord : approves
    Developer --> ProjectRecord : works in
    ProjectRecord "1" *-- "1" RequirementsSet : holds
    ProjectRecord "1" *-- "0..1" DomainConcepts : holds
    ProjectRecord "1" *-- "1" TaskBreakdown : holds
    ProjectRecord "1" --> "1..*" AIAgentSkill : builds or changes
    DomainConcepts --> RequirementsSet : extracted from
    DomainConcepts --> OrgModel : aligned with
    TaskBreakdown --> RequirementsSet : traces to
    AIAgentSkill --> SkillCategory : belongs to
    OrgModel --> DomainConcepts : models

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
| AIAgentSkill | One skill: its `SKILL.md`, scripts, references and completion gate | `.github/skills/[name]/` | Organization |
| ProjectRecord | One iteration project: folders, plan, task files, tracking, metadata | `OrgDocument/projects/[NN] - [Name]/` | Organization |
| RequirementsSet | The project's requirements and goals | `artifacts/Analysis/requirements.*`, `goals.*` | Organization |
| DomainConcepts | Extracted domain concepts and their alignment with the org model | `artifacts/Analysis/domain-concepts.*`, `domain-alignment.*` | Organization |
| TaskBreakdown | Tasks, effort estimates, schedule and milestones | `artifacts/Analysis/task-breakdown.*` and the planning files | Organization |
| OrgModel | The organization's process models | `OrgDocument/orgModel/` | Organization |
| SkillCategory | The stages of the skill catalogue | `.github/skills/README.md` | Organization |

## Business Rules

1. Every iteration project has a project record before any analysis starts.
2. The Project Owner approves the plan before tasks start, and signs off before release. In solo mode the Developer may record this approval for themself.
3. An AI agent skill is released only when its gate passes and the suite's checks pass.
4. Every requirement, task and check traces back to the project record it belongs to.
5. Changes to the org model are made only through the Process, Change and Model Integration stage.
