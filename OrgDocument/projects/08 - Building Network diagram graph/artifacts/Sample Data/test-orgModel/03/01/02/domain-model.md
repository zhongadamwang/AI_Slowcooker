<!-- Identifier: D-01.2 -->

# SCM Control System — Domain Model

**Parent Process**: [eService Express Operations](../domain-model.md)  
**Hierarchy Level**: 2

## Domain Class Diagram

```mermaid
classDiagram
    class SCMParent:::actor {
        +requestPackageLoad()
    }
    class SCMJobProcedure:::actor {
        +package_revision: String
        +expected_counts: Integer
        +completion_marker: String
    }
    class SCMHMI:::actor {
        +showRecipe()
    }
    class WITSReceiver:::actor {
        +receiveWitsData()
    }
    class SCMDCInterface:::boundary {
        +readSavedPackage()
    }
    class WITSBox:::boundary {
        +sendWitsData()
    }
    class DataCollector:::control {
        +transferValues()
        +applyWitsSelections()
    }
    class PLC:::entity {
        +unit_number: Integer
        +provideRecipe()
    }

    SCMParent --> SCMDCInterface : requests package load
    SCMDCInterface --> SCMJobProcedure : reads package
    SCMDCInterface --> DataCollector : hands over package
    DataCollector --> PLC : transfers values
    DataCollector --> WITSBox : applies selections
    PLC --> SCMHMI : makes recipe available
    WITSBox --> WITSReceiver : sends WITS data
    SCMDCInterface ..> SCMParent : reports load

    classDef actor fill:#e1f5fe
    classDef boundary fill:#e8f5e8
    classDef control fill:#fff3e0
    classDef entity fill:#f3e5f5
```

## Key Domain Concepts

| Term | Type | Description |
|------|------|-------------|
| SCM Control Processing | actor | Parent control requesting the package load. |
| JobProcedure Package | actor | Shared table holding the locked package and WITS selections. |
| HMI | actor | Receives the confirmed recipe for the Field Operator. |
| Pason / NOV | actor | External recipient of WITS data. |
| SCMDC Interface | boundary | Interface of the SCMDC application that reads the shared package table. A transfer-success notice is a later-phase addition. |
| WITS Box | boundary | Sends WITS data to the external system. |
| Data Collector | control | Workflow view of the SCMDC application that moves data among the PLC, HMI and WITS box. |
| PLC | entity | Source and holder of unit and step values. |

## Relationships to Parent Domain

- Inherits context from the [eService Express Operations Domain Model](../domain-model.md), including the RecipePackage, UnitAssignment, WITSConfiguration and DeliveryVerification business entities.
- `SCM Control Processing` maps to the `SCMControlSystem` control in the parent diagram.
