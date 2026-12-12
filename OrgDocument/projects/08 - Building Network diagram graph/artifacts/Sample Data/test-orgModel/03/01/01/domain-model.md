<!-- Identifier: D-01.1 -->

# eService Express — Domain Model

**Parent Process**: [eService Express Operations](../domain-model.md)  
**Hierarchy Level**: 2

## Domain Class Diagram

```mermaid
classDiagram
    class ExpressParent:::actor {
        +requestOperation()
    }
    class SharedJobProcedure:::actor {
        +package_revision: String
        +completion_marker: String
    }
    class ExpressService:::boundary {
        +acceptRequest()
        +returnResult()
    }
    class RecipeWorkflow:::control {
        +reviewPackage()
        +confirmAndLock()
        +unlockPackage()
    }
    class JobRecord:::entity {
        +ticket_number: String
        +job_status: String
        +readJobAndSteps()
    }

    ExpressParent --> ExpressService : requests operation
    ExpressService --> RecipeWorkflow : routes operation
    RecipeWorkflow --> JobRecord : reads and updates
    RecipeWorkflow --> SharedJobProcedure : saves locked package
    RecipeWorkflow ..> ExpressService : returns result
    ExpressService ..> ExpressParent : returns result

    classDef actor fill:#e1f5fe
    classDef boundary fill:#e8f5e8
    classDef control fill:#fff3e0
    classDef entity fill:#f3e5f5
```

## Key Domain Concepts

| Term | Type | Description |
|------|------|-------------|
| eService Express Application | actor | Parent control requesting a package operation. |
| JobProcedure Package | actor | Shared table that receives the locked package and WITS selections for SCMDC to read. |
| eService Express Service Interface | boundary | Accepts package requests and returns their result. |
| Recipe Package Workflow | control | Reviews, confirms, locks, unlocks and saves the package. See its [domain model](01/domain-model.md). |
| Job Record | entity | Job data, status and ordered recipe steps. |

## Relationships to Parent Domain

- Inherits context from the [eService Express Operations Domain Model](../domain-model.md), including the Job, RecipePackage, ProcedureStep and WITSConfiguration business entities.
- `eService Express Application` maps to the `EServiceExpress` control in the parent diagram.
