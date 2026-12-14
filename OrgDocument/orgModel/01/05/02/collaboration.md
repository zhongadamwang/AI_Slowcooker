<!-- Identifier: C-05-02 -->

# 02 - Use-Case and UI Models Boundary — Level 2

**Parent Process**: [05 - Design and Visualization Boundary](../collaboration.md)
**Hierarchy Level**: 2
**Decomposed From**: `UseCaseUIModeling` (05 - Design and Visualization Boundary)
**Diagram Status**: Generated 2026-12-13 (PRJ-10 T06)
**Source Requirements**: PRJ-10 R-014 to R-019, R-025 to R-028; [target structure](../../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md) section 4

## Participants

- **Developer** (actor): Runs the iteration project and asks the AI Assistant for this work.
- **AI Assistant** (boundary): The role that runs the skills for the Developer (DD-003).
- **Use-Case Modeling** (control): `usecase-generatemodel`: writes a boundary's use-case model and scripts.
- **UI Modeling** (control): `ui-generatemodel`: writes a software boundary's UI model.
- **Alignment Validation** (control): `model-validatealignment`: checks that the boundary's models agree.
- **Model Folder** (entity): The boundary's folder, with its main.md, domain model and diagrams.
- **Requirements Set** (entity): The project's requirements.
- **Use-Case Model** (entity): `use-case-model.md/.json`.
- **Use-Case Script** (entity): One file per use case in `use-case-scripts/`.
- **UI Model** (entity): `ui-model.md/.json`; class defined in model 02.
- **Alignment Report** (entity): The validator's report in the project's Analysis folder.

## Interaction Diagram

```mermaid
sequenceDiagram
    %% Stereotypes: Developer=actor | AIAssistant=boundary | UseCaseModeling=control, UIModeling=control, AlignmentValidation=control | ModelFolder=entity, RequirementsSet=entity, UseCaseModel=entity, UseCaseScript=entity, UIModel=entity, AlignmentReport=entity
    %% Not decomposed: UseCaseModeling, UIModeling, AlignmentValidation (each is one skill; PRJ-10 DD-005)
    participant Developer@{ "type": "actor", "label": "Developer" }

    box Use-Case and UI Modeling
        participant AIAssistant@{ "type": "boundary", "label": "AI Assistant" }
        participant UseCaseModeling@{ "type": "control", "label": "Use-Case Modeling" }
        participant UIModeling@{ "type": "control", "label": "UI Modeling" }
        participant AlignmentValidation@{ "type": "control", "label": "Alignment Validation" }
        participant ModelFolder@{ "type": "entity", "label": "Model Folder" }
        participant RequirementsSet@{ "type": "entity", "label": "Requirements Set" }
        participant UseCaseModel@{ "type": "entity", "label": "Use-Case Model" }
        participant UseCaseScript@{ "type": "entity", "label": "Use-Case Script" }
        participant UIModel@{ "type": "entity", "label": "UI Model" }
        participant AlignmentReport@{ "type": "entity", "label": "Alignment Report" }
    end

    Developer->>AIAssistant: Model use cases and UI for a boundary
    AIAssistant->>ModelFolder: Read the declared boundary type
    alt Boundary type unknown
        AIAssistant-->>Developer: Declare software or non-software first
    else Type declared
        AIAssistant->>UseCaseModeling: Generate the use-case model
        UseCaseModeling->>ModelFolder: Read domain model, process and collaboration
        UseCaseModeling->>RequirementsSet: Read the boundary's requirements
        UseCaseModeling->>UseCaseModel: Write actors and use cases
        UseCaseModeling->>UseCaseScript: Write one script per use case
        opt Software boundary
            AIAssistant->>UIModeling: Generate the UI model
            UIModeling->>UseCaseModel: Read the use cases
            UIModeling->>UIModel: Write entries and aggregations
        end
        AIAssistant->>AlignmentValidation: Check the models agree
        AlignmentValidation->>ModelFolder: Read the domain model
        AlignmentValidation->>AlignmentReport: Write the result
        AIAssistant-->>Developer: Models aligned, or the mismatches
    end
```

## Key Interactions

- The **boundary type** decides the path: `unknown` stops, `non-software` gets a use-case model only, `software` gets both models.
- **Alignment Validation** ends every modeling round; a failing round is fixed before prototyping starts.
