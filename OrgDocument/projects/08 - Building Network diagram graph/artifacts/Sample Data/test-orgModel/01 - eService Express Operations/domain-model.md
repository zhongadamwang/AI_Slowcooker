<!-- Identifier: D-01 -->

# eService Express Operations — Domain Model

**Hierarchy Level**: 0
**Source Requirements**: [R-001]–[R-011], [R-013]–[R-020], [R-022], [R-023], [R-029], [R-031], [R-052], [R-054], [R-060], [R-061], [R-063]

The first diagram shows the participants of the Level 0 collaboration. The second shows the first-release business entities from the project domain analysis (ENT-001 to ENT-007). `ActualVolume` (ENT-008) is deferred to a later release and is not modeled.

## Domain Class Diagram

```mermaid
classDiagram
    class Supervisor:::actor {
        +reviewProcedure()
        +confirmPackage()
    }
    class FieldOperator:::actor {
        +viewRecipe()
        +editPermittedValues()
    }
    class PasonNOV:::actor {
        +receiveWitsData()
    }
    class eServiceUI:::boundary {
        +presentPackage()
    }
    class RecipeWorkflow:::control {
        +loadPackage()
        +lockRevision()
        +publishPackage()
    }
    class JobRecord:::entity {
        +readJobAndSteps()
    }
    class HMI:::boundary {
        +showRecipe()
    }
    class SCMDCInterface:::boundary {
        +receivePackage()
    }
    class WITSBox:::boundary {
        +sendWitsData()
    }
    class DataCollector:::control {
        +transferValues()
        +applyWitsSelections()
    }
    class PLC:::entity {
        +provideRecipe()
    }

    Supervisor --> eServiceUI : reviews and confirms
    eServiceUI --> RecipeWorkflow : loads and confirms package
    RecipeWorkflow --> JobRecord : reads and locks
    JobRecord ..> RecipeWorkflow : returns job data
    RecipeWorkflow ..> eServiceUI : returns package
    RecipeWorkflow --> SCMDCInterface : publishes package
    SCMDCInterface --> DataCollector : delivers package
    DataCollector --> PLC : transfers values
    DataCollector --> WITSBox : applies selections
    PLC --> HMI : makes recipe available
    FieldOperator --> HMI : views and edits
    WITSBox --> PasonNOV : sends WITS data

    classDef actor fill:#e1f5fe
    classDef boundary fill:#e8f5e8
    classDef control fill:#fff3e0
    classDef entity fill:#f3e5f5
```

## Business Entity Diagram (First Release)

```mermaid
classDiagram
    class Job:::entity {
        +ticket_number: String
    }
    class RecipePackage:::entity {
        +revision: String
        +locked: Boolean
        +sync_time_utc: String
    }
    class ProcedureStep:::entity {
        +original_step_number: Integer
        +stage_type_id: Integer
        +target_volume: Decimal
        +origin: String
    }
    class UnitAssignment:::entity {
        +unit_number: Integer
    }
    class PressureProfile:::entity {
        +low_test_pressure: Decimal
        +high_test_pressure: Decimal
        +job_maximum_pressure: Decimal
    }
    class WITSConfiguration:::entity {
        +unit: Integer
        +index: Integer
        +selection: String
    }
    class DeliveryVerification:::entity {
        +expected_counts: Integer
        +completion_marker: String
    }

    Job "1" --> "0..1" RecipePackage : latest confirmed
    Job "1" --> "1" PressureProfile : has
    Job "1" --> "1..3" UnitAssignment : involves
    RecipePackage "1" *-- "*" ProcedureStep : contains
    RecipePackage "1" --> "0..1" WITSConfiguration : selects
    RecipePackage "1" --> "0..1" DeliveryVerification : verified by

    classDef entity fill:#f3e5f5
```

Cardinalities come from the project domain analysis and still need validation with the domain owner.

## Key Domain Concepts

| Term | Type | Description |
|------|------|-------------|
| Job Supervisor | actor | Reviews and confirms the package, and may act as the Field Operator with approval authority. |
| Field Operator | actor | Views the recipe on the HMI and may edit permitted values before pumping. |
| Pason/NOV | actor | External recipient of WITS data. |
| eService Express UI | boundary | Entry point for the Job Supervisor into eService Express. |
| Recipe Package Workflow | control | Loads, locks, and publishes the confirmed package. Decomposed into the [RecipeWorkflow Boundary](01-RecipeWorkflowBoundary/main.md). |
| Job Record | entity | Holds job data and the ordered recipe steps. |
| HMI | boundary | Entry point for the Field Operator into the SCM Control System. |
| SCMDC Interface | boundary | Interface of the SCMDC application used to exchange data with eService Express. |
| WITS Box | boundary | Sends WITS data to the external system. |
| Data Collector | control | Workflow view of the SCMDC application that moves data among the PLC, HMI, and WITS box. |
| PLC | entity | Source and holder of unit and step values. |

SCMDC Interface and Data Collector are views of the same SCMDC application. See [vocabulary.md](vocabulary.md).

## Business Entities

| Entity | Definition | Source |
|--------|------------|--------|
| Job | Ticketed job whose procedure and recipe are reviewed before confirmation and lock. | ENT-001; R-001, R-002, R-008, R-039, R-054 |
| RecipePackage | Latest confirmed job recipe made available to SCMDC after review and lock. | ENT-002; R-002, R-003, R-029, R-039, R-054 |
| ProcedureStep | Ordered step that keeps its original step number, including gaps after filtering. Stage-type IDs follow the confirmed mapping in [vocabulary.md](vocabulary.md). | ENT-003; R-005, R-006, R-020, R-022, R-023 |
| UnitAssignment | Associates a participating unit with a ticket by unit number, up to three units. On reconnect the assignment is restored automatically and the supervisor reviews the unit's targets. | ENT-004; R-007, R-009, R-063 |
| PressureProfile | Low-test, high-test, and editable job-maximum pressure. HMI owns trip and overpressure control. | ENT-005; R-010, R-011, R-060, R-061 |
| WITSConfiguration | Per-job unit, index, and selection values supplied by eService as JSON. | ENT-006; R-031 |
| DeliveryVerification | Completeness evidence from expected counts and a completion marker. | ENT-007; R-052 |

## Open Items

- Unit reconnect (REQ-CHG-001): the assignment is restored automatically and the supervisor reviews the unit's targets. The review mechanism is not specified.
- Stage-type mapping source or version and the WITS interface specification citation were not supplied.
- Cardinalities and attribute lists are provisional until reviewed by the domain owner.
