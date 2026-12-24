<!-- Identifier: D-05-02 -->

# 02 - Use-Case and UI Models Boundary — Domain Model

**Hierarchy Level**: 2

UseCaseModel, UseCaseScript and AlignmentReport are defined here. ModelFolder and UIModel are drawn here by name only; they are defined in [05](../domain-model.md). The UI model's entries and aggregations (UIModelEntry, Aggregation) are defined only in [process 02's domain model](../../../02/domain-model.md), which the skills read (DD-001), and are not drawn here. RequirementsSet is organization master data, defined in [the organization's domain model](../../../domain-model.md).

## Domain Class Diagram

```mermaid
classDiagram
    class ModelFolder:::entity
    class RequirementsSet:::entity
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
    class UIModel:::entity
    class AlignmentReport:::entity {
        +scope: string
        +passed: bool
        +mismatches: list
    }
    UseCaseModel --> RequirementsSet : traces to
    UseCaseModel "1" *-- "1..*" UseCaseScript : one per use case

    classDef actor fill:#e1f5fe
    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

## Entities

| Class | What it is | Defined | Owner |
|---|---|---|---|
| UseCaseModel | A boundary's actors and use cases | here | UseCaseModeling |
| UseCaseScript | One use case's flows | here | UseCaseModeling |
| AlignmentReport | The alignment check's result | here | AlignmentValidation |

## Relationships to Other Models

- ModelFolder **holds** UIModel, for a software boundary only ([05](../domain-model.md)).
- UIModel **aggregates** DomainConcepts ([the organization's domain model](../../../domain-model.md)) through its entries.
- ScreenInventory in [05/03](../03/domain-model.md) **is derived from** UIModel.
- UseCaseModel **traces to** RequirementsSet ([the organization's domain model](../../../domain-model.md)).
- ModelFolder **holds** UseCaseModel (stated in [05](../domain-model.md)).
- AlignmentReport **checks** ModelFolder (stated in [05](../domain-model.md)).

## Business Rules

1. A boundary's type must be declared before any use-case or UI model is made.
2. Only a software boundary gets a UI model.
3. Every use case traces to at least one requirement.
4. A UI model entry refers only to entities defined in its own boundary's domain model.
5. Every modeling round ends with an alignment check.
