<!-- Identifier: P-03 -->

# Package Coordinator - Process Flow

**Parent Process**: [RecipeWorkflow Boundary](../process.md)  
**Hierarchy Level**: 4

```mermaid
flowchart TD
    Start([Package operation requested]) --> Entry[Accept and route operation]
    Entry --> Operation{Requested operation}
    Operation -->|Review| Load[Read job, ordered steps and package state]
    Load --> Review[Return reviewable package]
    Review --> End([Return result])
    Operation -->|Confirm| Confirm[Confirm package before lock]
    Confirm --> Lock[Lock as a new revision and set status Confirmed]
    Lock --> Save[Save locked package and WITS selections to JobProcedure]
    Save --> End
    Operation -->|Unlock before start| Unlock[Unlock package and return job to Pending]
    Unlock --> End
```

## Process Description

1. The Package Coordinator requests review, confirmation or unlock through the coordinator interface.
2. For review, Package Review reads the job, ordered procedure steps and package state, then returns a reviewable package (R-001, R-005).
3. For confirmation, Revision Lock confirms the package before locking it as a new revision and setting the job status Confirmed (R-002, R-039, R-054, R-064).
4. The SCMDC Adapter saves the locked package, expected counts, completion marker, synchronization time and selected WITS configuration to JobProcedure for SCMDC to read (R-003, R-029, R-031, R-052).
5. Before the job starts, an unlock returns the job to Pending. A started job cannot be unlocked under the existing requirements (R-064, R-065).

## Boundary Rules Applied

- **VR-1**: Only the parent Package Coordinator actor sends into this boundary.
- **VR-2**: The coordinator interface receives the request before the internal controls.

## Error Handling

The existing models do not specify package rejection, rollback or table-write failure handling. The parent publication use case records that an unsuccessful save is reported, without defining recovery.
