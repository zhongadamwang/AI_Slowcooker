<!-- Identifier: D-05 -->

# 05 - Design and Visualization Boundary — Domain Model

**Hierarchy Level**: 1

The artifacts this stage reads and writes. RequirementsSet, DomainConcepts and OrgModel are drawn here by name only; they are defined in [model 01](../domain-model.md). ModelFolder and UIModel are defined here because more than one child uses them. The other artifacts are defined in the children.

## Domain Class Diagram

```mermaid
classDiagram
    class RequirementsSet:::entity
    class DomainConcepts:::entity
    class OrgModel:::entity
    class ModelFolder:::entity {
        +number: string
        +boundaryType: string
        +level: int
        +name: string
        +documents: list
    }
    class UIModel:::entity {
        +model_id: String
        +entries: UIModelEntry[]
        +model_type: String
    }
    class UIPrototype:::entity
    class CollaborationDiagram:::entity
    class ProcessNode:::entity
    class MigrationReport:::entity
    class UseCaseModel:::entity
    class UIModelEntry:::entity
    class AlignmentReport:::entity
    class ScreenInventory:::entity
    class Screen:::entity
    ModelFolder "1" *-- "0..1" UIModel : holds, software only
    UIPrototype --> UIModel : prototypes
    ModelFolder "1" *-- "1" CollaborationDiagram : holds
    ModelFolder "1" *-- "0..*" ModelFolder : sub-models
    ProcessNode --> ModelFolder : decomposed into
    MigrationReport --> ModelFolder : renames
    ModelFolder "1" *-- "0..1" UseCaseModel : holds
    UIModel "1" *-- "1..*" UIModelEntry : entries
    AlignmentReport --> ModelFolder : checks
    ScreenInventory --> UIModel : derived from
    Screen "many" --> "1" UIModelEntry : traces to

    classDef actor fill:#e1f5fe
    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

## Entities

| Class | What it is | Defined | Owner |
|---|---|---|---|
| ModelFolder | A numbered model folder, written in 05/01 and read in 05/02 | here | ProcessModeling |
| UIModel | A boundary's UI model, written in 05/02 and read in 05/03 | here; the skills' authority is [model 02](../../02/domain-model.md) (DD-001) | UseCaseUIModeling |

## Exposed from Sub-Domains

Classes defined in a sub-domain, shown here because a relationship crosses that sub-domain's boundary.

| Class | Home | Exposed because |
|---|---|---|
| AlignmentReport | [02 - Use-Case and UI Models Boundary](02/domain-model.md) | Relates to ModelFolder |
| CollaborationDiagram | [01 - Process Modeling and Hierarchy Boundary](01/domain-model.md) | Relates to ModelFolder |
| MigrationReport | [01 - Process Modeling and Hierarchy Boundary](01/domain-model.md) | Relates to ModelFolder |
| ProcessNode | [01 - Process Modeling and Hierarchy Boundary](01/domain-model.md) | Relates to ModelFolder |
| Screen | [03 - UI Prototyping Boundary](03/domain-model.md) | Relates to UIModelEntry |
| ScreenInventory | [03 - UI Prototyping Boundary](03/domain-model.md) | Relates to UIModel |
| UIModelEntry | [02 - Use-Case and UI Models Boundary](02/domain-model.md) | Relates to Screen and UIModel |
| UIPrototype | [03 - UI Prototyping Boundary](03/domain-model.md) | Relates to UIModel |
| UseCaseModel | [02 - Use-Case and UI Models Boundary](02/domain-model.md) | Relates to ModelFolder |

## Relationships to Other Models

- DomainConcepts **is extracted from** RequirementsSet ([model 01](../domain-model.md)).
- The children's artifacts (CollaborationDiagram, UseCaseModel, UIModel, ScreenInventory and others) are parts of OrgModel or UIPrototype.
- The UI model classes are defined in [model 02](../../02/domain-model.md) (DD-001).
- OrgModel **models** DomainConcepts (stated in [model 01](../domain-model.md)).
- OrgModel **folders** ModelFolder (stated in [model 01](../domain-model.md)).

## Business Rules

1. Process models come before boundary models, and boundary models before prototypes.
2. Only a software boundary with an aligned UI model is prototyped.
3. The org model map is rebuilt after models change.
