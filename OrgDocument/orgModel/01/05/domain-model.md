<!-- Identifier: D-05 -->

# 05 - Design and Visualization Boundary — Domain Model

**Hierarchy Level**: 1

The artifacts this stage reads and writes. RequirementsSet, DomainConcepts and OrgModel are summaries of the classes in [model 01](../domain-model.md); UIPrototype is defined here. The detailed artifacts are in the children.

## Domain Class Diagram

```mermaid
classDiagram
    class RequirementsSet:::entity {
        +requirements: list
        +goals: list
    }
    class DomainConcepts:::entity {
        +entities: list
        +relationships: list
    }
    class OrgModel:::entity {
        +rootPath: path
        +processes: list
    }
    class ModelFolder:::entity {
        +number: string
        +boundaryType: string
    }
    class UIModel:::entity {
        +model_id: String
        +entries: UIModelEntry[]
    }
    class UIPrototype:::entity {
        +folder: path
        +screens: list
        +designDocument: path
        +feedbackLog: path
    }
    OrgModel --> DomainConcepts : models
    OrgModel "1" *-- "1..*" ModelFolder : folders
    ModelFolder "1" *-- "0..1" UIModel : holds, software only
    UIPrototype --> UIModel : prototypes

    classDef actor fill:#e1f5fe
    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

## Entities

| Class | What it is | Defined | Owner |
|---|---|---|---|
| RequirementsSet | The project's requirements (summary) | [model 01](../domain-model.md) | UseCaseUIModeling |
| DomainConcepts | The project's concepts (summary) | [model 01](../domain-model.md) | ProcessModeling |
| OrgModel | The organization's models (summary) | [model 01](../domain-model.md) | ProcessModeling |
| ModelFolder | A numbered model folder (summary) | [05/01](01/domain-model.md) | ProcessModeling |
| UIModel | A boundary's UI model (summary) | [model 02](../../02/domain-model.md) (DD-001) | UseCaseUIModeling |
| UIPrototype | The project's prototype folder | here | UIPrototyping |

## Relationships to Other Models

- DomainConcepts **is extracted from** RequirementsSet ([model 01](../domain-model.md)).
- The children's artifacts (CollaborationDiagram, UseCaseModel, UIModel, ScreenInventory and others) are parts of OrgModel or UIPrototype.
- The UI model classes are defined in [model 02](../../02/domain-model.md) (DD-001).

## Business Rules

1. Process models come before boundary models, and boundary models before prototypes.
2. Only a software boundary with an aligned UI model is prototyped.
3. The org model map is rebuilt after models change.
