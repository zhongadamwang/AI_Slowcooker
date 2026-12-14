<!-- Identifier: C-05 -->

# 05 - Design and Visualization Boundary — Level 1

**Parent Process**: [01 - EDPS Skill Development Process](../collaboration.md)
**Hierarchy Level**: 1
**Decomposed From**: `DesignVisualization` (01 - EDPS Skill Development Process)
**Diagram Status**: Generated 2026-12-13 (PRJ-10 T06)
**Source Requirements**: PRJ-10 R-014 to R-019, R-025 to R-028; [target structure](../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md) section 4

## Participants

- **Developer** (actor): Runs the iteration project and asks the AI Assistant for this work.
- **Project Owner** (actor): Reviews the prototype through the Developer.
- **AI Assistant** (boundary): The role that runs the skills for the Developer (DD-003).
- **Process Modeling and Hierarchy** (control): Draws diagrams, decomposes and documents models, builds the map.
- **Use-Case and UI Models** (control): Writes and aligns each boundary's use-case and UI models.
- **UI Prototyping** (control): Builds and reviews clickable prototypes.
- **Requirements Set** (entity): The project's requirements.
- **Domain Concepts** (entity): The project's concepts.
- **Org Model** (entity): The organization's models, where the new folders are written.
- **Model Folder** (entity): A numbered model folder, written in 05/01 and read in 05/02.
- **UI Model** (entity): A software boundary's UI model, written in 05/02 and read in 05/03.
- **UI Prototype** (entity): The project's `artifacts/UI Prototype/` folder.

## Interaction Diagram

```mermaid
sequenceDiagram
    %% Stereotypes: Developer=actor, ProjectOwner=actor | AIAssistant=boundary | ProcessModeling=control, UseCaseUIModeling=control, UIPrototyping=control | RequirementsSet=entity, DomainConcepts=entity, OrgModel=entity, ModelFolder=entity, UIModel=entity, UIPrototype=entity
    participant Developer@{ "type": "actor", "label": "Developer" }
    participant ProjectOwner@{ "type": "actor", "label": "Project Owner" }

    box Design and Visualization
        participant AIAssistant@{ "type": "boundary", "label": "AI Assistant" }
        participant ProcessModeling@{ "type": "control", "label": "Process Modeling and Hierarchy" }
        %% Decomposition: ProcessModeling → 01/collaboration.md
        participant UseCaseUIModeling@{ "type": "control", "label": "Use-Case and UI Models" }
        %% Decomposition: UseCaseUIModeling → 02/collaboration.md
        participant UIPrototyping@{ "type": "control", "label": "UI Prototyping" }
        %% Decomposition: UIPrototyping → 03/collaboration.md
        participant RequirementsSet@{ "type": "entity", "label": "Requirements Set" }
        participant DomainConcepts@{ "type": "entity", "label": "Domain Concepts" }
        participant OrgModel@{ "type": "entity", "label": "Org Model" }
        participant ModelFolder@{ "type": "entity", "label": "Model Folder" }
        participant UIModel@{ "type": "entity", "label": "UI Model" }
        participant UIPrototype@{ "type": "entity", "label": "UI Prototype" }
    end

    Developer->>AIAssistant: Design the work for this task
    AIAssistant->>ProcessModeling: Model the processes
    ProcessModeling->>DomainConcepts: Read the concepts
    ProcessModeling->>ModelFolder: Write model folders and diagrams
    ProcessModeling->>OrgModel: Refresh metadata and build the map
    AIAssistant->>UseCaseUIModeling: Model use cases and UI per boundary
    UseCaseUIModeling->>RequirementsSet: Read the requirements
    UseCaseUIModeling->>ModelFolder: Write use-case models
    UseCaseUIModeling->>UIModel: Write UI models
    opt Software boundary with a UI model
        AIAssistant->>UIPrototyping: Build the prototype
        UIPrototyping->>UIModel: Read the UI model
        UIPrototyping->>UIPrototype: Write screens, flows and design document
        AIAssistant-->>Developer: Prototype ready
        Developer->>ProjectOwner: Walk through the prototype
        ProjectOwner-->>Developer: Feedback
        Developer->>AIAssistant: Record the feedback
        AIAssistant->>UIPrototyping: Log and route the feedback
    end
    AIAssistant-->>Developer: Design ready
```

## Key Interactions

- The three groups run in order: models first, then boundary models, then prototypes.
- Prototyping happens only for a software boundary that has a UI model.
