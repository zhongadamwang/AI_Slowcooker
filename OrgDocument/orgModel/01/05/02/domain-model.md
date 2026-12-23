<!-- Identifier: D-05-02 -->

# 02 - Use-Case and UI Models Boundary — Domain Model

**Hierarchy Level**: 2

UseCaseModel, UseCaseScript and AlignmentReport are defined here. **UIModel, UIModelEntry and Aggregation are defined in [model 02's domain model](../../../02/domain-model.md)**, which the skills read (DD-001); the entries below are summaries with that model as the authority. ModelFolder and RequirementsSet are summaries of the classes in [05/01](../01/domain-model.md) and [model 01](../../domain-model.md).

## Domain Class Diagram

```mermaid
classDiagram
    class ModelFolder:::entity {
        +number: string
        +boundaryType: string
    }
    class RequirementsSet:::entity {
        +requirements: list
    }
    class UseCaseModel:::entity {
        +boundaryId: string
        +actors: list
        +useCases: list
    }
    class UseCaseScript:::entity {
        +useCaseId: string
        +mainFlow: list
        +alternateFlows: list
        +requirementRefs: list
    }
    class UIModel:::entity {
        +model_id: String
        +model_type: String
        +entries: UIModelEntry[]
    }
    class UIModelEntry:::entity {
        +entry_id: String
        +ui_concept_name: String
        +domain_entity_refs: String[]
    }
    class Aggregation:::entity {
        +aggregation_id: String
        +member_entities: String[]
    }
    class AlignmentReport:::entity {
        +scope: string
        +passed: bool
        +mismatches: list
    }
    ModelFolder "1" *-- "0..1" UseCaseModel : holds
    UseCaseModel "1" *-- "1..*" UseCaseScript : one per use case
    UseCaseModel --> RequirementsSet : traces to
    UIModel "1" *-- "1..*" UIModelEntry : entries
    UIModelEntry "1" --> "1" Aggregation : produced by
    AlignmentReport --> ModelFolder : checks

    classDef actor fill:#e1f5fe
    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

## Entities

| Class | What it is | Defined | Owner |
|---|---|---|---|
| ModelFolder | A boundary's folder (summary) | [05/01](../01/domain-model.md) | UseCaseModeling |
| RequirementsSet | The project's requirements (summary) | [model 01](../../domain-model.md) | UseCaseModeling |
| UseCaseModel | A boundary's actors and use cases | here | UseCaseModeling |
| UseCaseScript | One use case's flows | here | UseCaseModeling |
| UIModel | A boundary's UI model (summary) | [model 02](../../../02/domain-model.md) (DD-001) | UIModeling |
| UIModelEntry | One UI-facing concept (summary) | [model 02](../../../02/domain-model.md) | UIModeling |
| Aggregation | Domain entities combined into one UI concept (summary) | [model 02](../../../02/domain-model.md) | UIModeling |
| AlignmentReport | The alignment check's result | here | AlignmentValidation |

## Relationships to Other Models

- ModelFolder **holds** UIModel, for a software boundary only ([05](../domain-model.md)).
- UIModel **aggregates** DomainConcepts ([model 01](../../domain-model.md)) through its entries.
- ScreenInventory in [05/03](../03/domain-model.md) **is derived from** UIModel.
- UseCaseModel **traces to** RequirementsSet ([model 01](../../domain-model.md)).

## Business Rules

1. A boundary's type must be declared before any use-case or UI model is made.
2. Only a software boundary gets a UI model.
3. Every use case traces to at least one requirement.
4. A UI model entry refers only to entities defined in its own boundary's domain model.
5. Every modeling round ends with an alignment check.
