<!-- Identifier: C-01 -->

# 01 - EDPS Skill Development Process — Collaboration

**Hierarchy Level**: 0  
**Source Requirements**: PRJ-10 R-007, R-014, R-015, R-046; [target structure](../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md) section 3

## Participants

External actors:

- **Developer**: runs the iteration project. The only actor that sends into the boundary.
- **Project Owner**: asks for the improvement, approves the plan and signs off. Talks only to the Developer.

Inside the EDPS Skill Development boundary:

- **AI Assistant** (boundary): the role through which the Developer reaches the skills (DD-003).
- **Eight stage controls**, each decomposed into a child model: [Project Initialization and Tracking](01/collaboration.md), [Requirements Processing](02/collaboration.md), [Domain Analysis](03/collaboration.md), [Planning](04/collaboration.md), [Design and Visualization](05/collaboration.md), [Process, Change and Model Integration](06/collaboration.md), [Compliance and Validation](07/collaboration.md), [Orchestration and Meta](08/collaboration.md).
- **Artifacts** (entities): Project Record, Requirements Set, Domain Concepts, Task Breakdown, Org Model and AI Agent Skill. More than one stage uses each of them, so their classes are defined in [domain-model.md](domain-model.md); each stage's own artifacts are defined in its child model.

## Interaction Diagram

```mermaid
sequenceDiagram
    %% Stereotypes: Developer=actor, ProjectOwner=actor | AIAssistant=boundary | ProjectTracking=control, RequirementsProcessing=control, DomainAnalysis=control, Planning=control, DesignVisualization=control, ChangeIntegration=control, ComplianceValidation=control, OrchestrationMeta=control | ProjectRecord=entity, RequirementsSet=entity, DomainConcepts=entity, TaskBreakdown=entity, OrgModel=entity, AIAgentSkill=entity
    participant Developer@{ "type": "actor", "label": "Developer" }
    participant ProjectOwner@{ "type": "actor", "label": "Project Owner" }

    box EDPS Skill Development
        participant AIAssistant@{ "type": "boundary", "label": "AI Assistant" }
        participant ProjectTracking@{ "type": "control", "label": "Project Initialization and Tracking" }
        %% Decomposition: ProjectTracking → 01/collaboration.md
        participant RequirementsProcessing@{ "type": "control", "label": "Requirements Processing" }
        %% Decomposition: RequirementsProcessing → 02/collaboration.md
        participant DomainAnalysis@{ "type": "control", "label": "Domain Analysis" }
        %% Decomposition: DomainAnalysis → 03/collaboration.md
        participant Planning@{ "type": "control", "label": "Planning" }
        %% Decomposition: Planning → 04/collaboration.md
        participant DesignVisualization@{ "type": "control", "label": "Design and Visualization" }
        %% Decomposition: DesignVisualization → 05/collaboration.md
        participant ChangeIntegration@{ "type": "control", "label": "Process, Change and Model Integration" }
        %% Decomposition: ChangeIntegration → 06/collaboration.md
        participant ComplianceValidation@{ "type": "control", "label": "Compliance and Validation" }
        %% Decomposition: ComplianceValidation → 07/collaboration.md
        participant OrchestrationMeta@{ "type": "control", "label": "Orchestration and Meta" }
        %% Decomposition: OrchestrationMeta → 08/collaboration.md
        participant ProjectRecord@{ "type": "entity", "label": "Project Record" }
        participant RequirementsSet@{ "type": "entity", "label": "Requirements Set" }
        participant DomainConcepts@{ "type": "entity", "label": "Domain Concepts" }
        participant TaskBreakdown@{ "type": "entity", "label": "Task Breakdown" }
        participant OrgModel@{ "type": "entity", "label": "Org Model" }
        participant AIAgentSkill@{ "type": "entity", "label": "AI Agent Skill" }
    end

    ProjectOwner->>Developer: Request a skill improvement
    Developer->>AIAssistant: Start an iteration project
    AIAssistant->>OrchestrationMeta: Recommend the skill sequence
    AIAssistant->>ProjectTracking: Create the project record
    ProjectTracking->>ProjectRecord: Write folders, plan and tracking
    AIAssistant->>RequirementsProcessing: Ingest the source material
    RequirementsProcessing->>RequirementsSet: Write requirements and goals
    AIAssistant->>DomainAnalysis: Extract and align domain concepts
    DomainAnalysis->>RequirementsSet: Read requirements and goals
    DomainAnalysis->>OrgModel: Read existing models
    DomainAnalysis->>DomainConcepts: Write concepts and alignment
    AIAssistant->>Planning: Derive, estimate and schedule tasks
    Planning->>RequirementsSet: Read requirements, goals and scope
    Planning->>TaskBreakdown: Write tasks, estimates and schedule
    AIAssistant-->>Developer: Plan ready
    Developer->>ProjectOwner: Ask for plan approval
    ProjectOwner-->>Developer: Plan approved
    Developer->>AIAssistant: Record the approved plan
    AIAssistant->>ProjectTracking: Write the plan and tracking
    ProjectTracking->>TaskBreakdown: Read tasks, estimates and schedule
    ProjectTracking->>ProjectRecord: Write project plan and task tracking
    loop Each task
        Developer->>AIAssistant: Work on the next task
        AIAssistant->>DesignVisualization: Model processes, use cases and UI
        DesignVisualization->>DomainConcepts: Read the concepts
        DesignVisualization->>RequirementsSet: Read the requirements
        DesignVisualization->>OrgModel: Draft diagrams and model folders
        AIAssistant->>OrchestrationMeta: Build or change the skill
        OrchestrationMeta->>ProjectRecord: Read the project's outputs
        OrchestrationMeta->>AIAgentSkill: Write SKILL.md, scripts and gate
        AIAssistant->>ComplianceValidation: Run gates, tests and model checks
        ComplianceValidation->>OrgModel: Check the models
        ComplianceValidation->>AIAgentSkill: Run each skill's checks
        AIAssistant->>ProjectTracking: Record task progress
    end
    AIAssistant->>ChangeIntegration: Apply accepted changes
    ChangeIntegration->>DomainConcepts: Read alignment and proposals
    ChangeIntegration->>OrgModel: Update model documents
    AIAssistant-->>Developer: Iteration ready for review
    Developer->>ProjectOwner: Ask for sign-off
```

## Key Interactions

- **Developer and AI Assistant**: every request enters through the AI Assistant, which chooses the stage and its skills.
- **Developer and Project Owner**: two approvals per iteration, the plan and the sign-off.
- **Stages and artifacts**: each stage writes its own artifacts and reads those of earlier stages; for example Planning reads the Requirements Set, and Domain Analysis reads the Org Model. The diagram shows these reads, which is why the shared artifacts are defined at this level (entity placement, 2026-12-23).
