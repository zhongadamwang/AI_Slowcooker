# RecipeWorkflow Boundary - Level 1

**Parent Process**: [01 - eService Express Operations](../collaboration.md)  
**Hierarchy Level**: 1  
**Decomposed From**: `RecipeWorkflow` (01 - eService Express Operations)

The internal participants are conceptual and inferred from the parent interactions, not verified implementation components. `PackageData` represents logical job and package state, not a new physical store.

```mermaid
sequenceDiagram
    %% BOUNDARY SUMMARY
    %% B-1 RecipeWorkflow Boundary
    %%         Participants: WorkflowAPI (boundary), PackageCoord (control), PackageReview (control), RevisionLock (control), SCMDCAdapter (control), PackageData (entity)
    %%         Decomposable: PackageCoord
    %%         External actor: RecipeWF, with SCMDC as an outbound-only recipient
    %% Stereotypes: RecipeWF=actor, SCMDC=actor | WorkflowAPI=boundary, PackageCoord=control, PackageReview=control, RevisionLock=control, SCMDCAdapter=control | PackageData=entity
    participant RecipeWF as "Recipe Package Workflow"
    participant SCMDC as "SCMDC Interface"

    box rgb(235, 245, 255) "RecipeWorkflow Boundary"
        participant WorkflowAPI as "Recipe Workflow API"
        participant PackageCoord as "Package Coordinator"
        participant PackageReview as "Package Review"
        participant RevisionLock as "Revision Lock"
        participant SCMDCAdapter as "SCMDC Adapter"
        participant PackageData as "Job and Package Data"
    end

    RecipeWF->>WorkflowAPI: Request package review or confirmation
    WorkflowAPI->>PackageCoord: Route requested operation
    alt Review package
        PackageCoord->>PackageReview: Load job and ordered procedure steps
        PackageReview->>PackageData: Read job and package data
        PackageData-->>PackageReview: Return job, steps and package state
        PackageReview-->>WorkflowAPI: Return reviewable package
    else Confirm and publish
        PackageCoord->>RevisionLock: Confirm package before lock
        RevisionLock->>PackageData: Lock latest confirmed revision
        PackageData-->>RevisionLock: Return locked revision
        PackageCoord->>SCMDCAdapter: Publish locked package and WITS selections
        SCMDCAdapter->>SCMDC: Send package and selected WITS configuration
        PackageCoord-->>WorkflowAPI: Return confirmation and publication result
    end
    WorkflowAPI-->>RecipeWF: Return package or confirmation result
```

**Source Requirements**: R-001–R-007, R-024–R-027, R-031–R-032, R-039, R-052, R-054, R-056, R-058
