<!-- Identifier: D-01 -->

# RecipeWorkflow Boundary - Domain Model

**Parent Process**: [01 - eService Express Operations](../domain-model.md)  
**Hierarchy Level**: 1

## Domain Class Diagram

```mermaid
classDiagram
    class RecipeWF:::actor {
        +operation: String
        +requestPackage()
    }
    class SCMDC:::actor {
        +receivePackage()
    }
    class WorkflowAPI:::boundary {
        +operation: String
        +routeRequest()
    }
    class PackageCoord:::control {
        +job_id: String
        +coordinatePackage()
    }
    class PackageReview:::control {
        +procedure_steps: ProcedureStep[]
        +loadReviewPackage()
    }
    class RevisionLock:::control {
        +confirmed_revision: String
        +lockLatestRevision()
    }
    class SCMDCAdapter:::control {
        +wits_selections: JSON
        +publishPackage()
    }
    class PackageData:::entity {
        +job_id: String
        +revision: String
        +package_state: String
    }

    RecipeWF "1" --> "1" WorkflowAPI : submits request
    WorkflowAPI "1" --> "1" PackageCoord : routes operation
    PackageCoord "1" --> "1" PackageReview : review request
    PackageReview "1" --> "1" PackageData : reads package data
    PackageCoord "1" --> "1" RevisionLock : confirms revision
    RevisionLock "1" --> "1" PackageData : locks revision
    PackageCoord "1" --> "1" SCMDCAdapter : publishes package
    SCMDCAdapter "1" --> "1" SCMDC : sends package and WITS selections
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
| SCMDC Interface | actor | Outbound recipient for the package and WITS selections |
| Recipe Workflow API | boundary | Entry point for package workflow requests |
| Package Coordinator | control | Routes review and confirmation operations |
| Package Review | control | Reads job and ordered procedure-step data for review |
| Revision Lock | control | Locks the latest confirmed revision |
| SCMDC Adapter | control | Sends the locked package and selected WITS configuration |
| Job and Package Data | entity | Logical job, step and package state used by the workflow |

## Relationships to Parent Domain

- This conceptual view refines the `RecipeWorkflow` control in the parent collaboration.
- `PackageData` is a logical representation of data used by the parent `JobRecord`; no separate physical store is asserted.
