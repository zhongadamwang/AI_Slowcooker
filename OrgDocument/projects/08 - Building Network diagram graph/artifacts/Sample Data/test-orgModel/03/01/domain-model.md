<!-- Identifier: D-01 -->

# eService Express Operations — Domain Model

**Hierarchy Level**: 1
**Last Updated**: 2026-11-28
**Source Requirements**: [R-001]–[R-011], [R-013]–[R-020], [R-022], [R-029], [R-031], [R-045], [R-049], [R-052]–[R-054], [R-060], [R-061], [R-063], [R-064]–[R-068], [R-082], [R-092]–[R-094]

The first diagram shows the participants of the Level 1 collaboration and their conceptual relationships. The internals of the two sub-boundaries are modeled in the [eService Express](01/domain-model.md) and [SCM Control System](02/domain-model.md) domain models. The second diagram shows the first-release business entities from the project domain analysis (ENT-001 to ENT-007). `ActualVolume` (ENT-008) is deferred to a later release and is not modeled.

## Domain Class Diagram

```mermaid
classDiagram
    class EServiceExpressOps:::actor {
        +receiveConfirmation()
    }
    class Supervisor:::actor {
        +reviewProcedure()
        +confirmPackage()
    }
    class FieldOperator:::actor {
        +viewRecipe()
        +confirmProcedure()
        +editPermittedValues()
        +programManually()
    }
    class PasonNOV:::actor {
        +receiveWitsData()
    }
    class eServiceUI:::boundary {
        +presentPackage()
    }
    class EServiceExpress:::control {
        +confirmAndLock()
        +unlockPackage()
        +savePackage()
    }
    class JobProcedure:::entity {
        +package_revision: Integer
        +expected_counts: Integer
        +completion_marker: String
    }
    class HMI:::boundary {
        +showRecipe()
    }
    class SCMControlSystem:::control {
        +readPackage()
        +transferValues()
        +sendWitsData()
    }

    eServiceUI ..> EServiceExpressOps : reports confirmation
    Supervisor --> eServiceUI : reviews and confirms
    eServiceUI --> EServiceExpress : confirms and locks package
    EServiceExpress --> JobProcedure : saves package
    SCMControlSystem --> JobProcedure : reads package
    SCMControlSystem --> HMI : makes recipe available
    FieldOperator --> HMI : views and edits
    SCMControlSystem ..> PasonNOV : sends WITS data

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
        +job_status: String
    }
    class RecipePackage:::entity {
        +revision: Integer
        +locked: Boolean
        +sync_time_utc: String
    }
    class ProcedureStep:::entity {
        +original_step_number: Integer
        +sequence: Integer
        +stage_type_id: Integer
        +other_description: String
        +target_volume: Decimal
        +rate: Decimal
        +density: Decimal
        +yield: Decimal
        +water_required: Decimal
        +sack_weight: Decimal
        +water_density: Decimal
        +safe_pump_time_min: Integer
    }
    class UnitAssignment:::entity {
        +unit_number: Integer
        +target_share_percent: Integer
    }
    class PressureProfile:::entity {
        +pressure_test_required: Boolean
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

    Job "1" --> "*" RecipePackage : confirmed revisions
    Job "1" --> "1" PressureProfile : has
    Job "1" --> "1..*" UnitAssignment : involves (first three sent)
    RecipePackage "1" *-- "*" ProcedureStep : contains
    RecipePackage "1" --> "0..1" WITSConfiguration : selects
    RecipePackage "1" --> "0..1" DeliveryVerification : verified by

    classDef entity fill:#f3e5f5
```

Cardinalities come from the project domain analysis, revised on 2026-11-28 for exchange contract v1 (one revision per Confirm and Lock; more than three units warn and only the first three are sent), and still need validation with the domain owner. Decimal attributes are sent to 0.01 and NULL means missing or not applicable (R-093). Recipe origin is deferred (R-023) and is no longer an attribute.

## Key Domain Concepts

| Term | Type | Description |
|------|------|-------------|
| eService Express Operations | actor | Parent control receiving the confirmation outcome. |
| Job Supervisor | actor | Reviews and confirms the package, and may act as the Field Operator with approval authority. The owner calls the role Field Supervisor. Only this person changes and confirms the package. |
| Field Operator | actor | Views the recipe and confirms the procedure on the HMI (R-082), may edit permitted values before pumping, and enters the full program in Field Supervisor-authorized manual mode (R-053). |
| Pason/NOV | actor | External recipient of WITS data. |
| eService Express UI | boundary | Entry point for the Job Supervisor into eService Express. |
| eService Express Application | control | Confirms, locks, unlocks and saves the package. Decomposed into the [eService Express Boundary](01/main.md), which contains the recipe package workflow and job record. |
| JobProcedure Package | entity | The confirmed package revision, expected counts, completion marker and WITS selections in the shared local-database table that SCMDC reads. |
| HMI | boundary | Entry point for the Field Operator into the SCM Control System. |
| SCM Control Processing | control | Reads the package, transfers values to the HMI through the PLC and sends WITS data. Decomposed into the [SCM Control System Boundary](02/main.md), which contains the SCMDC interface, Data Collector, PLC and WITS box. |

The SCMDC Interface and Data Collector inside the SCM Control System are views of the same SCMDC application. See [vocabulary.md](vocabulary.md).

## Business Entities

| Entity | Definition | Source |
|--------|------------|--------|
| Job | Ticketed job whose procedure and recipe are reviewed before confirmation and lock. It carries a status: Pending (11), Confirmed (12), Started (18) and Pumping Completed (19), or the as-built Ready (5) and Transmitted (10). Release one receives no events, so eService Express does not show Started or Pumping Completed (R-092). InProgress is deprecated from this scope. Only operational jobs take part. | ENT-001; R-001, R-002, R-008, R-039, R-054, R-064, R-065, R-067, R-092 |
| RecipePackage | A confirmed revision of the job recipe, saved in the JobProcedure table of the local database that SCMDC reads after review and lock. Each Confirm and Lock creates a new revision and SCMDC uses the highest; there is no concurrency lock. No schema-version field. | ENT-002; R-002, R-003, R-029, R-039, R-054, R-093 |
| ProcedureStep | Ordered pumping step (up to 30 per unit) that keeps its original step number, including gaps after filtering. Stage type IDs: 2 Spacer, 3 Lead, 4 Tail, 5 Displacement, 6 Preflush, 99 Other (description up to 16 characters). Required fields follow the stage type; a missing one is NULL and warns (R-094). Displacement target volume is 0. | ENT-003; R-005, R-006, R-013–R-020, R-022, R-046, R-089, R-094 |
| UnitAssignment | Associates a participating unit with a ticket by unit number, with a whole-number target share (0–100, total exactly 100%). Unit volumes are rounded down to 0.01 m³ with the remainder on the last unit. More than three units warn and only the first three are sent. Assignment eligibility and reconnect behavior are deferred (SCOPE-CHG-001). | ENT-004; R-007, R-009, R-045, R-063, R-085 |
| PressureProfile | Low-test, high-test and job-maximum pressure (MPa), all entered upstream in eService with no calculation; job maximum is a new eService field. The pressure-test-required flag is informational. Block and warning rules are in R-060 and R-061. HMI owns trip and overpressure control. | ENT-005; R-010, R-011, R-049, R-060, R-061 |
| WITSConfiguration | Per-job unit, index, and selection values in the shared job data, which SCMDC keeps reading. The Rate Source is at index 23; index 22 is never written. | ENT-006; R-031 |
| DeliveryVerification | Expected counts and a completion marker in the package. The SCMDC transfer-success notice is defined in a later phase. | ENT-007; R-052, R-068 |

## Open Items

- Owner answers of 2026-11-25 (S13) are applied through REQ-CHG-003, REQ-CHG-004 and REQ-ADD-001, see the [as-built baseline](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Analysis/eservice-express-baseline.md). `Job` gained a status attribute. Owner answers of 2026-11-26 (S14, S15; REQ-CHG-005, REQ-CHG-006) renamed the pre-confirm status to Pending, added Pumping Completed, deferred the SCMDC notice and put Started on the HMI, so `DeliveryVerification` has no notice attribute in release 1. Owner answers of 2026-11-26 (S16, REQ-CHG-007) set the status flag values (Pending 11, Confirmed 12, Started 18, Pumping Completed 19) and made Job Set Up and the package read-only from Pumping Completed on. Owner answers of 2026-11-26 (S18, REQ-CHG-008) deprecated InProgress, had SCMDC and Controls confirm the status values, and named the tables: JobProcedure holds the confirmed package, and JobProgress holds the notices from SCMDC and Controls (later phase).
- Owner decisions of 2026-11-28 (S22, REQ-CHG-011) and SCOPE-CHG-001 are applied: revision per confirm, upstream pressures, target shares, release-one stage types and required fields, no origin, index 23, and unit assignment deferred.
- Cardinalities and attribute lists are provisional until reviewed by the domain owner.
