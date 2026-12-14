# SCM Control System Boundary - Level 2

**Parent Process**: [eService Express Operations](../collaboration.md)  
**Hierarchy Level**: 2  
**Decomposed From**: `SCMControlSystem` (eService Express Operations)

The participants come from the accepted PRJ-01 diagram D-002. The SCMDC Interface and the Data Collector are the interface and transfer workflow of the same SCMDC application, which has no human UI. SCMDC reads the JobProcedure table; eService Express does not push the package. Physical deployment and interfaces are not verified.

```mermaid
sequenceDiagram
    %% BOUNDARY SUMMARY
    %% B-1 SCM Control System Boundary
    %%         Participants: SCMDCInterface (boundary), WITSBox (boundary), DataCollector (control), PLC (entity)
    %%         Decomposable: DataCollector
    %%         External actor: SCMParent, with SCMJobProcedure, SCMHMI and WITSReceiver as outbound-only recipients
    %% Stereotypes: SCMParent=actor, SCMJobProcedure=actor, SCMHMI=actor, WITSReceiver=actor | SCMDCInterface=boundary, WITSBox=boundary, DataCollector=control, PLC=entity
    actor SCMParent as SCM Control Processing
    actor SCMJobProcedure as JobProcedure Package
    actor SCMHMI as HMI
    actor WITSReceiver as Pason / NOV

    box rgb(235, 255, 240) "SCM Control System Boundary"
        participant SCMDCInterface@{ "type": "boundary", "alias": "SCMDC Interface" }
        participant DataCollector@{ "type": "control", "alias": "Data Collector" }
        participant PLC@{ "type": "entity", "alias": "PLC" }
        participant WITSBox@{ "type": "boundary", "alias": "WITS Box" }
    end

    SCMParent->>SCMDCInterface: Load the locked package saved in JobProcedure
    SCMDCInterface->>SCMJobProcedure: Read package, expected counts, completion marker and WITS selections
    SCMDCInterface->>DataCollector: Hand over the locked package
    DataCollector->>PLC: Transfer job and step values
    DataCollector->>WITSBox: Set up WITS box from WITS flags
    PLC->>SCMHMI: Make confirmed recipe available
    WITSBox->>WITSReceiver: Send WITS data
    SCMDCInterface-->>SCMParent: Report package loaded
    Note over SCMDCInterface,DataCollector: Interface and workflow of the same SCMDC application, no human UI
    Note over PLC,SCMHMI: HMI edits do not return to eService in release 1, and the SCMDC notice is a later phase
```

**Source Requirements**: [R-003], [R-004], [R-024], [R-025], [R-031], [R-040], [R-052], [R-056], [R-058], [R-068], [R-082], [R-091]
