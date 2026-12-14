# Collaboration — Cementing Service Operations

**Hierarchy Level**: 0<br>
**Source Requirements**: [R-069]–[R-088] and related PRJ-01 requirements [R-001]–[R-003], [R-009], [R-011], [R-025], [R-058]

## Purpose and Status

This Level 0 collaboration describes the business handoffs in the S19 lifecycle at the level of the Cementing Service Operations boundary. It is a draft derived from the source process document; participants, system boundaries, and detailed interface behavior have not been independently validated. The boundary is a non-software organizational process, declared by the project owner on 2026-11-26.

The `EServiceExpressOperations` control is decomposed into [eService Express Operations Boundary](01/collaboration.md), which models the recipe package exchange in detail. Detail for the other controls is in [process.md](process.md) and has not been decomposed.

## Participants

External actors:

- **Oil Company** — Issues an invitation to bid, awards a proposal, and requests job scheduling. It is the only external party that sends into the boundary.
- **Drilling Company** — Receives operational visibility through the WITS process described by S19. The child model shows the WITS data going to Pason/NOV; whether Pason/NOV acts for the Drilling Company is not verified, and downstream behavior remains outside the PRJ-01 integration.

Participants inside the Cementing Service Operations boundary:

- **Customer Service Contact** (boundary) — The single point through which the Oil Company reaches engineering, sales, and dispatch.
- **Bid and Program Management** (control) — The Cementing Engineer reviews well information and develops the design, procedure, resource estimate, and proposal; Sales Personnel own contract pricing; the approved program is made available in eService.
- **Job Scheduling and Dispatch** (control) — The Dispatcher creates and revises the Call Sheet from the approved program, adjusts quantities, assigns equipment and personnel, designates the Field Supervisor, and calls out the crew.
- **eService Express Operations** (control, decomposed) — The Field Supervisor creates the job package, reviews and confirms the procedure and recipe, and coordinates field setup; the package reaches the Field Operator through the HMI. The recipe exchange across eService Express, SCMDC / Data Collector, PLC, HMI, and WITS box is modeled in the child boundary. Physical deployment and system-to-system contracts are not asserted here.
- **Job Completion and Billing** (control) — The Field Operator's actual quantities are compared with the plan, the Dispatcher records a change request when required, billing is finalized, and the post-job report is prepared.
- **Actual Volume**, **Change Request**, **Billing Record**, **Post-Job Report** (entities) — The job's actual quantities, change request, final billing, and post-job report, kept on the job record at completion (see [domain-model.md](domain-model.md)).

## Interaction Diagram

```mermaid
sequenceDiagram
    %% Stereotypes: OilCompany=actor, DrillingCompany=actor | CustomerContact=boundary, BidAndProgram=control, JobScheduling=control, EServiceExpressOperations=control, JobCloseout=control | ActualVolume=entity, ChangeRequest=entity, BillingRecord=entity, PostJobReport=entity
    actor OilCompany as Oil Company
    actor DrillingCompany as Drilling Company

    %% Boundary: Cementing Service Operations
    box "Cementing Service Operations"
        participant CustomerContact@{ "type": "boundary", "alias": "Customer Service Contact" }
        participant BidAndProgram@{ "type": "control", "alias": "Bid and Program Management" }
        participant JobScheduling@{ "type": "control", "alias": "Job Scheduling and Dispatch" }
        participant EServiceExpressOperations@{ "type": "control", "alias": "eService Express Operations" }
        %% Decomposition: EServiceExpressOperations → 01/collaboration.md
        participant JobCloseout@{ "type": "control", "alias": "Job Completion and Billing" }
        participant ActualVolume@{ "type": "entity", "alias": "Actual Volume" }
        participant ChangeRequest@{ "type": "entity", "alias": "Change Request" }
        participant BillingRecord@{ "type": "entity", "alias": "Billing Record" }
        participant PostJobReport@{ "type": "entity", "alias": "Post-Job Report" }
    end

    OilCompany->>CustomerContact: Invitation to bid, award decision, and schedule request
    CustomerContact->>BidAndProgram: Request design, procedure, proposal, and program approval
    CustomerContact->>JobScheduling: Schedule job from the approved program
    JobScheduling->>EServiceExpressOperations: Hand over Call Sheet, resources, and job package
    EServiceExpressOperations-->>DrillingCompany: Operational visibility through WITS (source-level flow)
    EServiceExpressOperations->>JobCloseout: Actual quantities and job observations
    JobCloseout->>ActualVolume: Record actual quantities
    JobCloseout->>ChangeRequest: Record a change request when required
    JobCloseout->>BillingRecord: Finalize billing
    JobCloseout->>PostJobReport: Prepare the post-job report
    Note over BidAndProgram,JobScheduling: The approved program is the source of the Call Sheet#59; only Sales may change contract pricing
    Note over EServiceExpressOperations,JobCloseout: Dispatch may change quantities, not rates
```

## Interaction Notes

- Dispatch may change quantities, not rates; only Sales may change contract pricing.
- The field operator's HMI confirmation described in S19 is a conflict with the supervisor's package-confirmation role in the existing model and is not represented as a settled message.
- Additional-unit participation, pressure-safety calculations, and live-data timing remain unresolved or unvalidated.
- S19's architecture diagram is not evidence that the components are physically deployed or connected exactly as drawn.
- Boundary rules: VR-1 holds because only the Oil Company sends into the boundary, VR-2 holds because it reaches the Customer Service Contact (a boundary) first, and VR-3 holds because only the `EServiceExpressOperations` control is decomposed.
