<!-- Identifier: P-01.1 -->

# eService Express — Process Flow

**Parent Process**: [eService Express Operations](../process.md)  
**Hierarchy Level**: 2

This flow covers the eService Express side of the exchange in [collaboration.md](collaboration.md). The detailed review, lock, publication and unlock interactions are refined in the [RecipeWorkflow child](01/process.md).

```mermaid
flowchart TD
    A(["eService Express Application requests a package operation"]) --> B["Service interface routes the operation to the Recipe Package Workflow"]
    B --> C["Workflow reads the job and ordered steps from the Job Record"]
    C --> D{"Requested operation?"}
    D -- "Review" --> R["Return the reviewable package"]
    D -- "Confirm and lock" --> L["Set status Confirmed and lock the latest revision"]
    L --> S["Save package, expected counts, completion marker and WITS selections to JobProcedure"]
    S --> R
    D -- "Unlock before the job starts" --> U["Unlock the package, job returns to Pending"]
    U --> R
    R --> Z(["Service interface returns the result"])
```

## Process Description

### 1. Receive the request
The eService Express Service Interface receives a review, confirm and lock, or unlock request and routes it to the Recipe Package Workflow.

### 2. Read and update the job record
The workflow reads the job and its ordered procedure steps, keeping original step numbers. On confirmation it locks the package as a new revision and sets the status Confirmed. On unlock it returns the job to Pending (R-005, R-039, R-064, R-065).

### 3. Save to JobProcedure
On confirmation the workflow saves the locked package, expected counts, completion marker and per-job WITS selections in the JobProcedure table that SCMDC reads (R-003, R-031, R-052). Only the first three units are saved, a unit over 30 steps drops the steps after the 30th, values are encoded to 0.01 with NULL for missing, and index 22 is never written; the supervisor has already been warned (R-006, R-007, R-031, R-093).

### 4. Return the result
The service interface returns the package or the operation result to the eService Express Application.

## Boundary Rules Applied

- **VR-1** (Single External Interface): All requests enter through the eService Express Service Interface.
- **VR-2** (Boundary-First Reception): The eService Express Service Interface is the first recipient of every inbound request.

## Error Handling

- **Invalid Request**: The service interface returns an error before engaging the workflow. Pressure-data blocking rules are described in the [parent process](../process.md).
- **Processing Failure**: The workflow does not save a partial package and returns the failure through the service interface.
