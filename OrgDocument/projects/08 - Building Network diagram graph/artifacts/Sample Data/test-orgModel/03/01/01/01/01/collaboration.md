# Package Coordinator Boundary - Level 4

**Parent Process**: [RecipeWorkflow Boundary](../collaboration.md)  
**Hierarchy Level**: 4  
**Decomposed From**: `PackageCoord` (RecipeWorkflow Boundary)

These are logical roles carried forward from the parent model, not verified implementation components. `PackageData` represents existing job and package state, not a separate physical store. The SCMDC Interface reads JobProcedure; the arrow to it represents availability of saved data, not a direct push. Routine data returns are implicit, and failure handling remains unspecified.

```mermaid
sequenceDiagram
    %% BOUNDARY SUMMARY
    %% B-1 Package Coordinator Boundary
    %%         Participants: CoordAPI (boundary), CoordLogic (control), PackageReview (control), RevisionLock (control), SCMDCAdapter (control), PackageData (entity)
    %%         External actor: CoordParent, with CoordSCMDC as an outbound-only recipient
    %% Stereotypes: CoordParent=actor, CoordSCMDC=actor | CoordAPI=boundary, CoordLogic=control, PackageReview=control, RevisionLock=control, SCMDCAdapter=control, PackageData=entity
    actor CoordParent as Package Coordinator
    actor CoordSCMDC as SCMDC Interface

    box rgb(243, 229, 245) "Package Coordinator Boundary"
        participant CoordAPI@{ "type": "boundary", "alias": "Package Coordinator Interface" }
        participant CoordLogic@{ "type": "control", "alias": "Coordination Logic" }
        participant PackageReview@{ "type": "control", "alias": "Package Review" }
        participant RevisionLock@{ "type": "control", "alias": "Revision Lock" }
        participant SCMDCAdapter@{ "type": "control", "alias": "SCMDC Adapter" }
        participant PackageData@{ "type": "entity", "alias": "Job and Package Data" }
    end

    CoordParent->>CoordAPI: Request review, confirmation or unlock
    CoordAPI->>CoordLogic: Route requested operation
    alt Review package
        CoordLogic->>PackageReview: Load job and ordered procedure steps
        PackageReview->>PackageData: Read job, steps and package state
        PackageReview-->>CoordAPI: Return reviewable package
    else Confirm and publish
        CoordLogic->>RevisionLock: Confirm package before lock
        RevisionLock->>PackageData: Lock as a new revision and set status Confirmed
        CoordLogic->>SCMDCAdapter: Save locked package and WITS selections to JobProcedure
        SCMDCAdapter->>CoordSCMDC: Make the saved package and WITS selections available to read
    else Unlock before the job starts
        CoordLogic->>RevisionLock: Unlock package
        RevisionLock->>PackageData: Return job to Pending
    end
    CoordAPI-->>CoordParent: Return package or operation result
```

**Source Requirements**: [R-001]–[R-007], [R-024]–[R-027], [R-031]–[R-032], [R-039], [R-052], [R-054], [R-056], [R-058], [R-064], [R-065], [R-068]
