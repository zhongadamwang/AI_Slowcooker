<!-- Identifier: P-01 -->

# RecipeWorkflow Boundary - Process Flow

**Parent Process**: [01 - eService Express Operations](../process.md)  
**Hierarchy Level**: 1

```mermaid
flowchart TD
    Start([Start]) --> Request[Receive review or confirmation request]
    Request --> Entry[Accept request through Workflow API]
    Entry --> Operation{Requested operation}
    Operation -->|Review| Load[Load job and ordered procedure steps]
    Load --> Present[Return reviewable package]
    Present --> End([End])
    Operation -->|Confirm| Confirm[Confirm package before lock]
    Confirm --> Lock[Lock the latest confirmed revision]
    Lock --> Publish[Publish locked package and selected WITS configuration to SCMDC]
    Publish --> Result[Return confirmation and publication result]
    Result --> End
```

## Process Description

### 1. Receive a workflow request

The parent Recipe Package Workflow requests package review or confirmation through the Workflow API.

### 2. Review package data

For review, the coordinator loads the current job and ordered procedure steps and returns a reviewable package. The diagram does not define how missing or invalid data is handled.

### 3. Confirm and lock the revision

For confirmation, the package is confirmed before the latest confirmed revision is locked.

### 4. Publish the confirmed package

The locked package and selected WITS configuration are sent through the SCMDC adapter to the SCMDC interface. A delivery acknowledgement is not shown in the source interaction.

## Boundary Rules Applied

- **VR-1** (Single External Interface): the Recipe Package Workflow actor is the only actor sending into Workflow API.
- **VR-2** (Boundary-First Reception): Workflow API is the first recipient of the parent request.

## Error Handling

The source collaboration does not specify package rejection, rollback, transport acknowledgement, or retry control details. The parent model notes a supervisor-initiated manual retry, but its control path is not defined here.
