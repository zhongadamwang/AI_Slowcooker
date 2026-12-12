# eService Express Boundary - Level 2

**Parent Process**: [eService Express Operations](../collaboration.md)  
**Hierarchy Level**: 2  
**Decomposed From**: `EServiceExpress` (eService Express Operations)

The internal participants are logical roles inferred from the parent collaboration, not verified implementation components. The recipe package workflow is refined in the [RecipeWorkflow child](01/collaboration.md). Saving to JobProcedure is a shared-table handoff that SCMDC reads, not a direct push to SCMDC.

```mermaid
sequenceDiagram
    %% BOUNDARY SUMMARY
    %% B-1 eService Express Boundary
    %%         Participants: ExpressService (boundary), RecipeWorkflow (control), JobRecord (entity)
    %%         Decomposable: RecipeWorkflow (decomposed)
    %%         External actor: ExpressParent, with SharedJobProcedure as an outbound-only recipient
    %% Stereotypes: ExpressParent=actor, SharedJobProcedure=actor | ExpressService=boundary, RecipeWorkflow=control, JobRecord=entity
    actor ExpressParent as eService Express Application
    actor SharedJobProcedure as JobProcedure Package

    box rgb(235, 255, 240) "eService Express Boundary"
        participant ExpressService@{ "type": "boundary", "alias": "eService Express Service Interface" }
        participant RecipeWorkflow@{ "type": "control", "alias": "Recipe Package Workflow" }
        %% Decomposition: RecipeWorkflow → 01/collaboration.md
        participant JobRecord@{ "type": "entity", "alias": "Job Record" }
    end

    ExpressParent->>ExpressService: Request package review, confirmation and lock, or unlock
    ExpressService->>RecipeWorkflow: Route the package operation
    RecipeWorkflow->>JobRecord: Read job and ordered steps, update status and locked revision
    alt Confirm and lock
        RecipeWorkflow->>SharedJobProcedure: Save locked package, expected counts, completion marker and WITS selections
    end
    RecipeWorkflow-->>ExpressService: Return package or operation result
    ExpressService-->>ExpressParent: Return result
    Note over RecipeWorkflow,JobRecord: A unit over 30 steps drops the steps after the 30th, with a supervisor warning
```

**Source Requirements**: [R-001]–[R-007], [R-024]–[R-027], [R-031]–[R-032], [R-039], [R-052], [R-054], [R-064], [R-065], [R-068], [R-092], [R-093]
