<!-- Identifier: D-03 -->

# Package Coordinator - Domain Model

**Parent Process**: [RecipeWorkflow Boundary](../domain-model.md)  
**Hierarchy Level**: 4

## Domain Class Diagram

```mermaid
classDiagram
    class CoordParent:::actor {
        +requestPackage()
    }
    class CoordSCMDC:::actor {
        +readSavedPackage()
    }
    class CoordAPI:::boundary {
        +routeRequest()
    }
    class CoordLogic:::control {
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

    CoordParent --> CoordAPI : requests operation
    CoordAPI --> CoordLogic : routes operation
    CoordLogic --> PackageReview : requests review
    PackageReview --> PackageData : reads package data
    CoordLogic --> RevisionLock : requests confirmation or unlock
    RevisionLock --> PackageData : updates revision and status
    CoordLogic --> SCMDCAdapter : requests save
    SCMDCAdapter --> CoordSCMDC : makes saved package available to read
    CoordAPI ..> CoordParent : returns result

    classDef actor fill:#e1f5fe
    classDef boundary fill:#e3f2fd
    classDef control fill:#e8f5e8
    classDef entity fill:#f3e5f5
```

## Key Domain Concepts

| Term | Type | Description |
|------|------|-------------|
| Package Coordinator | actor | Parent control requesting review, confirmation or unlock |
| SCMDC Interface | actor | Reads the saved package and WITS selections |
| Package Coordinator Interface | boundary | Entry point for coordination requests |
| Coordination Logic | control | Routes the requested package operation |
| Package Review | control | Reads the job and ordered procedure steps for review |
| Revision Lock | control | Locks each confirmation as a new revision, sets Confirmed and unlocks (meant before the job starts; not prevented after, R-092) |
| SCMDC Adapter | control | Saves the locked package and WITS selections to JobProcedure |
| Job and Package Data | entity | Logical job, step and package state used by the workflow |

## Relationships to Parent Domain

- This view refines `PackageCoord` in the [RecipeWorkflow model](../domain-model.md).
- `PackageData` represents the data used by the [Job Record in the eService Express model](../../domain-model.md), not a newly asserted physical store.
- Associations are conceptual; physical interfaces and cardinalities remain unverified.
