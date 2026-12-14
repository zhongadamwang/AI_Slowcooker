<!-- Identifier: P-01 -->

# RecipeWorkflow Boundary - Process Flow

**Parent Process**: [eService Express](../process.md)  
**Hierarchy Level**: 3

The detailed review, lock, publication and unlock interactions are refined in the [Package Coordinator child](01/collaboration.md).

```mermaid
flowchart TD
    Start([Start]) --> Request[Receive review or confirmation request]
    Request --> Entry[Accept request through Workflow API]
    Entry --> Operation{Requested operation}
    Operation -->|Review| Load[Load job and ordered procedure steps]
    Load --> Present[Return reviewable package]
    Present --> End([End])
    Operation -->|Confirm| Confirm[Confirm package before lock]
    Confirm --> Lock[Lock as a new revision and set status Confirmed]
    Lock --> Publish[Save locked package and WITS selections to the JobProcedure table that SCMDC reads]
    Publish --> Result[Return confirmation and save result]
    Operation -->|Unlock| Unlock[Unlock the package and return the job to Pending]
    Unlock --> End
    Result --> End
```

## Process Description

### 1. Receive a workflow request

The parent Recipe Package Workflow requests package review, confirmation or unlock through the Workflow API.

### 2. Review package data

For review, the coordinator loads the current job and ordered procedure steps and returns a reviewable package. The diagram does not define how missing or invalid data is handled.

### 3. Confirm and lock the revision

For confirmation, the package is confirmed and then locked as a new revision, and the job status becomes Confirmed; there is no concurrency lock (R-054). An unlock returns the job to Pending; release one cannot prevent it after the job starts (R-064, R-065, R-092).

### 4. Save the confirmed package

The locked package and selected WITS configuration are saved through the SCMDC adapter in the JobProcedure table that the SCMDC interface reads. SCMDC and Controls notices go to the JobProgress table in a later phase (R-068).

## Boundary Rules Applied

- **VR-1** (Single External Interface): the Recipe Package Workflow actor is the only actor sending into Workflow API.
- **VR-2** (Boundary-First Reception): Workflow API is the first recipient of the parent request.

## Error Handling

The source collaboration does not specify package rejection or rollback. If the table write fails, the result reports it and the Field Supervisor may authorize manual HMI operation (R-053).
