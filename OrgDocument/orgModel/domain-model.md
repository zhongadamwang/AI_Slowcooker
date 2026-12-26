<!-- Identifier: D-ORG -->

# Organization — Domain Model

Organization master data: the classes that set up the organization's fundamental concepts. The Organization owns them,
and every process references them by name, at any level.

## Domain Class Diagram

```mermaid
classDiagram
    class AIAgentSkill:::ai {
        +skillId: string
        +name: string
        +category: SkillCategory
        +skillFile: path
        +gateFile: path
        +scripts: list
        +runGate()
    }
    class DomainConcepts:::entity {
        +entities: list
        +concepts: list
        +terminology: list
        +alignment: path
        +relationships: list
    }
    class HierarchyMetadata:::entity {
        +rootProcess: string
        +schemaVersion: string
        +nodes: ProcessNode[]
        +hierarchyStatistics: object
        +lastUpdated: date
    }
    class OrgModel:::entity {
        +rootPath: path
        +processes: list
        +hierarchyIndex: path
    }
    class OrgModelMapPage:::entity {
        +path: path
        +models: list
        +entities: list
        +warnings: list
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
    class TaskBreakdown:::entity {
        +tasks: list
        +estimates: path
        +schedule: path
        +criticalPath: list
        +milestones: list
        +dependencies: list
        +phases: list
    }
    ProjectRecord "1" *-- "1" RequirementsSet : holds
    ProjectRecord "1" *-- "0..1" DomainConcepts : holds
    ProjectRecord "1" *-- "1" TaskBreakdown : holds
    ProjectRecord "1" --> "1..*" AIAgentSkill : builds or changes
    DomainConcepts --> RequirementsSet : extracted from
    DomainConcepts --> OrgModel : aligned with
    TaskBreakdown --> RequirementsSet : traces to
    AIAgentSkill --> SkillCategory : belongs to
    OrgModel --> DomainConcepts : models
    OrgModelMapPage --> HierarchyMetadata : built from
    HierarchyMetadata --> OrgModel : describes

    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

## Entities

| Class | What it is | Where it lives | Owner |
|---|---|---|---|
| AIAgentSkill | One skill: its `SKILL.md`, scripts, references and completion gate | `.github/skills/[name]/` | Organization |
| DomainConcepts | Extracted domain concepts and their alignment with the org model | `artifacts/Analysis/domain-concepts.*`, `domain-alignment.*` | Organization |
| HierarchyMetadata | Each process's hierarchy metadata and the orgModel index | `OrgDocument/orgModel/[NN]/hierarchy-metadata.json`, `hierarchy-index.json` | Organization |
| OrgModel | The organization's process models | `OrgDocument/orgModel/` | Organization |
| OrgModelMapPage | The org model map page of a model level | `OrgDocument/Model navigation/[folder]/org-model-map.html` | Organization |
| ProjectRecord | One iteration project: folders, plan, task files, tracking, metadata | `OrgDocument/projects/[NN] - [Name]/` | Organization |
| RequirementsSet | The project's requirements and goals | `artifacts/Analysis/requirements.*`, `goals.*` | Organization |
| SkillCategory | The stages of the skill catalogue | `.github/skills/README.md` | Organization |
| TaskBreakdown | Tasks, effort estimates, schedule and milestones | `artifacts/Analysis/task-breakdown.*` and the planning files | Organization |

## Lifecycles

### ProjectRecord

```mermaid
stateDiagram-v2
    [*] --> Initialized : Write folders, metadata and registry row / Write folders, plan and tracking
    Initialized --> Planned : Write project plan and task tracking
    Planned --> Development : (work on the first task starts)
    Development --> Complete : (the Project Owner signs off)
    Complete --> [*]
```

### Without a lifecycle

| Class | Reason |
|---|---|
| HierarchyMetadata | Rebuilt from the diagrams by each refresh, never edited by hand |
| OrgModel | The whole model, a collection always being updated; the entities in it have their own lifecycles |
