<!-- Identifier: D-01 -->

# 01 - EDPS Skill Development Process — Domain Model

**Hierarchy Level**: 0

The classes defined at this level are the artifacts that more than one stage uses (PRJ-10 DD-004). Each stage's own artifacts are defined in its child model, and appear here by name only when a relationship links them to a class outside that stage (see Exposed from Sub-Domains; entity placement rule, 2026-12-23). Each entity participant has a class with the same name (DD-002).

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
    class CheckReport:::entity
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
    class TaskFile:::entity
    class StatusReport:::entity
    class Requirement:::entity
    class W5HAnalysis:::entity
    class ScopeAnalysis:::entity
    class DomainAlignment:::entity
    class EffortEstimate:::entity
    class ProjectSchedule:::entity
    class ModelFolder:::entity
    class CollaborationDiagram:::entity
    class UseCaseModel:::entity
    class ImpactReport:::entity
    class ProcessMergePlan:::entity
    class IntegrationPlan:::entity
    class OrgModelUpdatePlan:::entity
    class HierarchyValidationReport:::entity
    class ComplianceReport:::entity
    class IntegrationTestReport:::entity
    class SkillRegistry:::entity
    class ProjectState:::entity
    ProjectOwner --> ProjectRecord : approves
    Developer --> ProjectRecord : works in
    ProjectRecord "1" *-- "1" RequirementsSet : holds
    ProjectRecord "1" *-- "0..1" DomainConcepts : holds
    ProjectRecord "1" *-- "1" TaskBreakdown : holds
    ProjectRecord "1" --> "1..*" AIAgentSkill : builds or changes
    DomainConcepts --> RequirementsSet : extracted from
    DomainConcepts --> OrgModel : aligned with
    TaskBreakdown --> RequirementsSet : traces to
    CheckReport --> AIAgentSkill : checks
    CheckReport --> OrgModel : checks
    AIAgentSkill --> SkillCategory : belongs to
    ProjectRecord "1" *-- "1..*" TaskFile : tasks
    TaskFile --> TaskBreakdown : generated from
    StatusReport --> ProjectRecord : reports on
    RequirementsSet "1" *-- "1..*" Requirement : holds
    W5HAnalysis --> RequirementsSet : analyses
    ScopeAnalysis --> RequirementsSet : analyses
    DomainAlignment --> DomainConcepts : aligns
    DomainAlignment --> OrgModel : compares with
    EffortEstimate --> TaskBreakdown : estimates
    ProjectSchedule --> TaskBreakdown : schedules
    OrgModel --> DomainConcepts : models
    OrgModel "1" *-- "1..*" ModelFolder : folders
    CollaborationDiagram --> DomainConcepts : drawn from
    UseCaseModel --> RequirementsSet : traces to
    ImpactReport --> OrgModel : traces through
    ProcessMergePlan --> DomainConcepts : places
    IntegrationPlan --> DomainConcepts : integrates
    IntegrationPlan --> OrgModel : targets
    OrgModelUpdatePlan --> OrgModel : changes
    HierarchyValidationReport --> OrgModel : checks
    ComplianceReport --> OrgModel : checks
    IntegrationTestReport --> AIAgentSkill : checks
    SkillRegistry "1" --> "1..*" AIAgentSkill : lists
    ProjectState --> ProjectRecord : progress of
    ProjectState --> AIAgentSkill : next to run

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
| AIAgentSkill | One skill: its `SKILL.md`, scripts, references and completion gate | `.github/skills/[name]/` | OrchestrationMeta |
| ProjectRecord | One iteration project: folders, plan, task files, tracking, metadata | `OrgDocument/projects/[NN] - [Name]/` | ProjectTracking |
| RequirementsSet | The project's requirements and goals | `artifacts/Analysis/requirements.*`, `goals.*` | RequirementsProcessing |
| DomainConcepts | Extracted domain concepts and their alignment with the org model | `artifacts/Analysis/domain-concepts.*`, `domain-alignment.*` | DomainAnalysis |
| TaskBreakdown | Tasks, effort estimates, schedule and milestones | `artifacts/Analysis/task-breakdown.*` and the planning files | Planning |
| OrgModel | The organization's process models | `OrgDocument/orgModel/` | DesignVisualization |
| SkillCategory | The stages of the skill catalogue | `.github/skills/README.md` | AIAgentSkill |

## Exposed from Sub-Domains

Classes defined in a sub-domain, shown here because a relationship crosses that sub-domain's boundary.

| Class | Home | Exposed because |
|---|---|---|
| CheckReport | [07 - Compliance and Validation Boundary](07/domain-model.md) | Relates to AIAgentSkill and OrgModel |
| CollaborationDiagram | [01 - Process Modeling and Hierarchy Boundary](05/01/domain-model.md) | Relates to DomainConcepts |
| ComplianceReport | [07 - Compliance and Validation Boundary](07/domain-model.md) | Relates to OrgModel |
| DomainAlignment | [03 - Domain Analysis Boundary](03/domain-model.md) | Relates to DomainConcepts and OrgModel |
| EffortEstimate | [04 - Planning Boundary](04/domain-model.md) | Relates to TaskBreakdown |
| HierarchyValidationReport | [07 - Compliance and Validation Boundary](07/domain-model.md) | Relates to OrgModel |
| ImpactReport | [06 - Process, Change and Model Integration Boundary](06/domain-model.md) | Relates to OrgModel |
| IntegrationPlan | [06 - Process, Change and Model Integration Boundary](06/domain-model.md) | Relates to DomainConcepts and OrgModel |
| IntegrationTestReport | [07 - Compliance and Validation Boundary](07/domain-model.md) | Relates to AIAgentSkill |
| ModelFolder | [05 - Design and Visualization Boundary](05/domain-model.md) | Relates to OrgModel |
| OrgModelUpdatePlan | [06 - Process, Change and Model Integration Boundary](06/domain-model.md) | Relates to OrgModel |
| ProcessMergePlan | [06 - Process, Change and Model Integration Boundary](06/domain-model.md) | Relates to DomainConcepts |
| ProjectSchedule | [04 - Planning Boundary](04/domain-model.md) | Relates to TaskBreakdown |
| ProjectState | [08 - Orchestration and Meta Boundary](08/domain-model.md) | Relates to AIAgentSkill and ProjectRecord |
| Requirement | [02 - Requirements Processing Boundary](02/domain-model.md) | Relates to RequirementsSet |
| ScopeAnalysis | [02 - Requirements Processing Boundary](02/domain-model.md) | Relates to RequirementsSet |
| SkillRegistry | [08 - Orchestration and Meta Boundary](08/domain-model.md) | Relates to AIAgentSkill |
| StatusReport | [01 - Project Initialization and Tracking Boundary](01/domain-model.md) | Relates to ProjectRecord |
| TaskFile | [01 - Project Initialization and Tracking Boundary](01/domain-model.md) | Relates to ProjectRecord and TaskBreakdown |
| UseCaseModel | [02 - Use-Case and UI Models Boundary](05/02/domain-model.md) | Relates to RequirementsSet |
| W5HAnalysis | [02 - Requirements Processing Boundary](02/domain-model.md) | Relates to RequirementsSet |

## Business Rules

1. Every iteration project has a project record before any analysis starts.
2. The Project Owner approves the plan before tasks start, and signs off before release. In solo mode the Developer may record this approval for themself.
3. An AI agent skill is released only when its gate passes and the suite's checks pass.
4. Every requirement, task and check traces back to the project record it belongs to.
5. Changes to the org model are made only through the Process, Change and Model Integration stage.
