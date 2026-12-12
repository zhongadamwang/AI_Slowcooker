<!-- Identifier: D-03 -->

# Cementing Service Operations — Domain Model

**Source Requirements**: [R-069]–[R-088] and related recipe-exchange requirements [R-001]–[R-003], [R-009], [R-011], [R-025], [R-058]

The model represents business information across the full lifecycle. Entities introduced from S19 are source-derived and remain subject to process-owner review. Detailed exchange fields remain in [eService Express Operations](01/domain-model.md).

## Domain Class Diagram

```mermaid
classDiagram
    class InvitationToBid:::entity
    class Well:::entity
    class BidProposal:::entity
    class CementingProgram:::entity
    class CustomerScheduleRequest:::entity
    class CallSheet:::entity
    class Job:::entity
    class RecipePackage:::entity
    class ProcedureStep:::entity
    class ResourceAssignment:::entity
    class PressureTest:::entity
    class UnitAssignment:::entity
    class OperationalObservation:::entity
    class ActualVolume:::entity
    class ChangeRequest:::entity
    class BillingRecord:::entity
    class PostJobReport:::entity

    InvitationToBid --> Well : describes
    BidProposal --> CementingProgram : proposes
    CementingProgram --> Well : designed for
    CallSheet --> CementingProgram : uses approved revision
    CallSheet --> CustomerScheduleRequest : fulfills
    Job --> CallSheet : initialized from
    Job --> RecipePackage : has confirmed package
    RecipePackage --> ProcedureStep : contains ordered steps
    Job --> ResourceAssignment : requires
    Job --> PressureTest : records
    Job --> UnitAssignment : includes
    Job --> OperationalObservation : collects
    Job --> ActualVolume : records
    Job --> ChangeRequest : may require
    Job --> BillingRecord : finalized as
    Job --> PostJobReport : reported by

    classDef entity fill:#f3e5f5
```

## Core Entities

| Entity | Definition | Traceability |
|---|---|---|
| InvitationToBid | Customer request for a cementing-service proposal, with well design and engineering information. | R-069 |
| Well | Well whose design and conditions inform program design and revision. | R-069, R-070, R-073, R-076 |
| BidProposal | Proposed service design, resource estimate, and pricing. | R-071, R-072 |
| CementingProgram | Approved cementing design and ordered procedure, revised when approved. | R-070, R-072, R-076–R-078 |
| CustomerScheduleRequest | Requested job date, drilling progress, and updated well conditions. | R-073 |
| CallSheet | Work order derived from an approved Program and associated with job resources and commercial information. | R-074, R-077, R-080 |
| Job | Operational work package created from the Call Sheet. | R-080; detailed status and exchange attributes are in the linked recipe-exchange model. |
| RecipePackage / ProcedureStep | Confirmed recipe and ordered procedure steps delivered for field use. | R-001–R-005 |
| ResourceAssignment | Equipment and personnel assigned to a job, including the field supervisor. | R-079 |
| PressureTest | Recorded test values and pass/fail outcome for connected piping. Safety calculations are not defined here. | R-081 |
| UnitAssignment | Association between an operational job and participating units. Participation behavior needs reconciliation. | R-009, R-085 |
| OperationalObservation | Observed pressure, pump rate, density, volume, or equipment status during execution. | R-084 |
| ActualVolume | Per-unit stage actuals; job-close comparison is described by S19, while exchange return remains later-phase scope. | R-021, R-086 |
| ChangeRequest | Justified request for a change arising from execution. | R-087 |
| BillingRecord | Final billing information, including actual quantities. | R-086, R-088 |
| PostJobReport | Final execution information, operational observations, and variations from plan. | R-088 |

## Relationships and Qualifications

- An InvitationToBid describes one or more Well records; a BidProposal proposes a CementingProgram.
- A CustomerScheduleRequest is fulfilled by a CallSheet based on an approved CementingProgram.
- A Job is initialized from its CallSheet and may have resource assignments, pressure tests, operational observations, actual quantities, change requests, billing, and a post-job report.
- The detailed Job, RecipePackage, ProcedureStep, UnitAssignment, PressureProfile, and WITSConfiguration definitions remain in the linked eService Express Operations model to avoid changing that hierarchy-managed boundary.
- Relationship cardinalities are provisional; S19 does not define all ownership and cardinality rules.

## Open Domain Decisions

- Clarify whether field-operator HMI confirmation is separate from supervisor package confirmation.
- Clarify whether an additional detected unit is only offered for participation or deemed assigned by the existing rule.
- Validate the piping-test acceptance criteria and any safety calculations with Controls and Operations; do not infer them from S19's “typical rule”.
- Define what constitutes final actual quantities and the relationship between Change Requests, billing, and post-job reporting.
