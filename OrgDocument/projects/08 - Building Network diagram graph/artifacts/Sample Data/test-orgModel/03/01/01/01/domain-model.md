<!-- Identifier: D-01 -->

# RecipeWorkflow Boundary - Domain Model

**Parent Process**: [eService Express](../domain-model.md)  
**Hierarchy Level**: 3

## Domain Class Diagram

```mermaid
classDiagram
    class RecipeWF:::actor {
        +operation: String
        +requestPackage()
    }
    class SCMDC:::actor {
        +readSavedPackage()
    }
    class WorkflowAPI:::boundary {
        +operation: String
        +routeRequest()
    }
    class PackageCoord:::control {
        +job_id: String
        +coordinatePackage()
    }
    RecipeWF "1" --> "1" WorkflowAPI : submits request
    WorkflowAPI "1" --> "1" PackageCoord : routes operation
    PackageCoord "1" --> "1" SCMDC : makes saved package available to read
    PackageCoord "1" ..> "1" WorkflowAPI : returns operation result
    WorkflowAPI "1" ..> "1" RecipeWF : returns result

    classDef actor fill:#e1f5fe
    classDef boundary fill:#e3f2fd
    classDef control fill:#e8f5e8
    classDef entity fill:#f3e5f5
```

## Key Domain Concepts

| Term | Type | Description |
|------|------|-------------|
| Recipe Package Workflow | actor | Parent control requesting review or confirmation |
| SCMDC Interface | actor | Reads the saved package and WITS selections from the JobProcedure table |
| Recipe Workflow API | boundary | Entry point for package workflow requests |
| Package Coordinator | control | Coordinates review, confirmation, publication and unlock; see its [domain model](01/domain-model.md) for internal concepts |

## Relationships to Parent Domain

- This conceptual view refines the `RecipeWorkflow` control in the parent collaboration.
- The child `PackageData` is a logical representation of data used by the parent `JobRecord`; no separate physical store is asserted.
