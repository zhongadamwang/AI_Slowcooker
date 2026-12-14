# RecipeWorkflow Boundary - Level 3

**Parent Process**: [eService Express](../collaboration.md)  
**Hierarchy Level**: 3  
**Decomposed From**: `RecipeWorkflow` (eService Express)

The internal participants are conceptual and inferred from the parent interactions, not verified implementation components. Review, revision locking, job and package data, and publication are refined in the [Package Coordinator child](01/collaboration.md). Saving to JobProcedure is a shared-table handoff, not a direct push to SCMDC. Routine internal returns are implicit at this level.

```mermaid
sequenceDiagram
    %% BOUNDARY SUMMARY
    %% B-1 RecipeWorkflow Boundary
    %%         Participants: WorkflowAPI (boundary), PackageCoord (control)
    %%         Decomposable: PackageCoord
    %%         External actor: RecipeWF, with SCMDC as an outbound-only recipient
    %% Stereotypes: RecipeWF=actor, SCMDC=actor | WorkflowAPI=boundary, PackageCoord=control
    actor RecipeWF as Recipe Package Workflow
    actor SCMDC as SCMDC Interface

    box rgb(255, 248, 225) "RecipeWorkflow Boundary"
        participant WorkflowAPI@{ "type": "boundary", "alias": "Recipe Workflow API" }
        participant PackageCoord@{ "type": "control", "alias": "Package Coordinator" }
        %% Decomposition: PackageCoord → 01/collaboration.md
    end

    RecipeWF->>WorkflowAPI: Request package review, confirmation or unlock
    WorkflowAPI->>PackageCoord: Route requested operation
    alt Review package
        PackageCoord-->>WorkflowAPI: Return reviewable job and ordered procedure steps
    else Confirm and publish
        PackageCoord->>SCMDC: Make locked package and WITS selections available in JobProcedure for SCMDC to read
        PackageCoord-->>WorkflowAPI: Return confirmation and save result
    else Unlock before the job starts
        PackageCoord-->>WorkflowAPI: Return unlock result, job returns to Pending
    end
    WorkflowAPI-->>RecipeWF: Return package or operation result
```

**Source Requirements**: [R-001]–[R-007], [R-024]–[R-027], [R-031]–[R-032], [R-039], [R-052], [R-054], [R-056], [R-058], [R-064], [R-065], [R-068], [R-092]
