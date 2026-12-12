# Collaboration — eService Express Operations

**Parent Process**: [Cementing Service Operations](../collaboration.md)<br>
**Hierarchy Level**: 1<br>
**Decomposed From**: `EServiceExpressOperations` (03 - Cementing Service Operations)

## Purpose
Describe the participants, boundaries, and interactions involved in the eService Express recipe-package process.

## Model Status
Project-derived model updated from the answered PRJ-01 integration decision questionnaire. The respondent marked the requirements baseline approved and the integration plan accepted; the model remains conceptual, and physical deployment/interface behavior is not verified. Updated 2026-11-28 to [exchange contract v1](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Analysis/exchange-contract-v1.md) (REQ-CHG-009, REQ-CHG-010, SCOPE-CHG-001, REQ-CHG-011).

## Scope and Traceability
**Source Requirements**: [R-001]–[R-007], [R-009], [R-024], [R-025], [R-027], [R-031]–[R-032], [R-039], [R-052]–[R-054], [R-056], [R-058], [R-064]–[R-068], [R-082], [R-090]–[R-092]. The delivery mechanism follows REQ-CHG-003, the status lifecycle follows REQ-ADD-001 and R-092, and the package content follows exchange contract v1.

The outbound first-release interaction is modeled in the [PRJ-01 collaboration diagrams](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Analysis/collaboration-diagrams.md#system-collaboration), diagram D-002. The corresponding requirements are R-001–R-007, R-024–R-027, R-031–R-032, R-039, R-052, R-054, R-056 and R-058. Boundary and naming decisions come from [answered integration decisions Q1–Q2](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Source%20Materials/integration-decision-questionnaire-answered.md#q2--vr-1-collaboration-boundary).

## Participants and Boundaries
- **Job Supervisor** — selects and reviews the job, confirms the package in eService Express, and may perform the Field Operator's HMI responsibilities with approval authority.
- **eService Express** — its boundary contains the UI, the eService Express application control (decomposed into the recipe workflow and job record) and the JobProcedure package; each Confirm and Lock creates a new revision, sets the status Confirmed and saves the package with expected counts, completion marker and per-job WITS selections in the JobProcedure table that SCMDC reads.
- **SCM Control System** — the logical boundary contains the HMI and the SCM control processing control, which is decomposed into the SCMDC/Data Collector application and interface, PLC, and WITS box. The questionnaire describes SCMDC as an application on the Toughbook host where eServiceExpress resides; physical co-location and interface deployment are not independently verified here.
- **Field Operator** — views the recipe, confirms the job procedure on the HMI (R-082) and may edit supported values before pumping. In Field Supervisor-authorized manual mode the operator enters the full program (R-053). The Job Supervisor may perform this role with approval authority.
- **Pason/NOV** — receives outbound WITS data from the WITS box; downstream WITS processing is outside this integration.
- **eService Express Operations** — the parent control in the Cementing Service Operations collaboration. It is an external actor here that only receives the outcome of the package confirmation; it sends nothing into either boundary, so VR-1 is unaffected.

The updated D-002 diagram separates the eService Express and SCM Control System boundaries. The Job Supervisor is the external actor entering eService Express; the Field Operator (or an authorized Job Supervisor acting in that role) is the single external actor entering the SCM Control System through the HMI. eService-to-SCMDC exchange is system-to-system, and Pason/NOV only receives outbound WITS data. This structure satisfies VR-1 in the current diagram; revalidate after any participant or boundary changes.

SCMDC Interface and Data Collector in D-002 are the interface and transfer workflow of the same SCMDC application, not separate applications. VR-1 counts distinct external actor-type senders into each boundary, not the number of interface participants; calls between system control/interface participants do not add an external actor. The broader bidirectional capability described in Q2 does not add HMI-to-eService return to release 1.

## Interaction Summary
The supervisor reviews and confirms a package in eService Express. Confirm and Lock Package creates a new revision, sets the job status Confirmed and saves it, with expected counts, a completion marker and the per-job WITS selections, in the JobProcedure table of the shared local database that SCMDC reads; SCMDC uses the highest confirmed revision for the ticket. The supervisor can unlock the package, which returns the job to Pending, and confirm it again. SCMDC transfers job and step values through the PLC to the HMI and sets up the WITS box from the WITS flags (Rate Source at index 23; index 22 is never written). The field operator, or the supervisor acting in that role, confirms the procedure on the HMI and may edit permitted values before pumping. The WITS box sends WITS data to Pason/NOV. If the package is unavailable, does not fit, is delayed or the program changes, the Field Supervisor authorizes manual HMI operation outside the system, and a job started manually stays manual. Release one sends no event notifications to eService Express, so Started is not shown there and Unlock after start cannot be prevented (known issue, R-092). HMI edits do not return to eService in release one. SCMDC and Controls notices in the JobProgress table, Pumping Completed and the change-request prompt are later phase (REQ-CHG-003, REQ-ADD-001, REQ-CHG-005 to REQ-CHG-011).

## Open Design Items
Screen layout, PLC mapping, measured capacity/performance (T08) and HMI safety/trip behavior remain outside the modeled detail. Unit assignment and reconnect behavior are deferred (SCOPE-CHG-001). The SCMDC notice, the Pumping Completed notification and the change request prompt are later phase. The accepted boundary decision is reflected in D-002 and passes VR-1 at the current diagram level; physical interfaces and implementation behavior remain subject to technical validation.

## Interaction Diagram

The following Level 1 collaboration is an abstracted view of PRJ-01 diagram D-002. The parent `EServiceExpressOperations` control of the [Cementing Service Operations collaboration](../collaboration.md) appears as an external actor that only receives the outcome of this boundary.

The boundary has two sub-boundaries. Each has its user-facing entry point and one control:

- **eService Express**: the `EServiceExpress` control is decomposed into the [eService Express Boundary](01/collaboration.md), which contains the recipe package workflow and job record. The [RecipeWorkflow Boundary](01/01/collaboration.md) is nested beneath it.
- **SCM Control System**: the `SCMControlSystem` control is decomposed into the [SCM Control System Boundary](02/collaboration.md), which contains the SCMDC interface, Data Collector, PLC and WITS box.

The JobProcedure package is the shared-table handoff between them. eService Express writes it and SCMDC reads it; it is not a direct push.

```mermaid
sequenceDiagram
    %% BOUNDARY SUMMARY
    %% B-1 eService Express: eServiceUI (boundary), EServiceExpress (control), JobProcedure (entity)
    %%         Decomposable: EServiceExpress (decomposed)
    %%         External actor: Supervisor
    %% B-2 SCM Control System: HMI (boundary), SCMControlSystem (control)
    %%         Decomposable: SCMControlSystem (decomposed)
    %%         External actor: FieldOperator
    %% PasonNOV and EServiceExpressOps only receive
    %% Stereotypes: EServiceExpressOps=actor, Supervisor=actor, FieldOperator=actor, PasonNOV=actor | eServiceUI=boundary, EServiceExpress=control, JobProcedure=entity | HMI=boundary, SCMControlSystem=control
    actor EServiceExpressOps as eService Express Operations
    actor Supervisor as Job Supervisor
    actor FieldOperator as Field Operator (or authorized Job Supervisor)
    actor PasonNOV as Pason / NOV

    %% Boundary: eService Express
    box rgb(235, 245, 255) "eService Express"
        participant eServiceUI@{ "type": "boundary", "alias": "eService Express UI" }
        participant EServiceExpress@{ "type": "control", "alias": "eService Express Application" }
        %% Decomposition: EServiceExpress → 01/collaboration.md
        participant JobProcedure@{ "type": "entity", "alias": "JobProcedure Package" }
    end

    %% Boundary: SCM Control System
    box rgb(235, 245, 255) "SCM Control System"
        participant HMI@{ "type": "boundary", "alias": "HMI" }
        participant SCMControlSystem@{ "type": "control", "alias": "SCM Control Processing" }
        %% Decomposition: SCMControlSystem → 02/collaboration.md
    end

    Supervisor->>eServiceUI: Select job and review procedure and recipe
    Supervisor->>eServiceUI: Confirm and lock the reviewed package
    eServiceUI->>EServiceExpress: Confirm and lock as a new revision, set status Confirmed
    EServiceExpress->>JobProcedure: Save locked package, expected counts, completion marker and WITS selections
    eServiceUI-->>EServiceExpressOps: Report package confirmed and locked
    SCMControlSystem->>JobProcedure: Read the highest confirmed revision and WITS selections
    SCMControlSystem->>HMI: Make confirmed recipe available
    FieldOperator->>HMI: View recipe, confirm the procedure and optionally edit permitted values before pumping
    SCMControlSystem-->>PasonNOV: Send WITS data through the WITS box
    Note over EServiceExpress,SCMControlSystem: JobProcedure is a shared-table handoff in the local database, not a direct push
    Note over FieldOperator,HMI: Job Supervisor may fulfill the Field Operator role with approval authority
    Note over HMI,SCMControlSystem: Release one returns no HMI edits and sends no events or SCMDC notice to eService Express
    opt Change needed (meant before the job starts; not prevented after, R-092)
        Supervisor->>eServiceUI: Unlock package, job returns to Pending
    end
    opt Package unavailable, does not fit, delayed or program changed
        FieldOperator->>HMI: Enter the full program manually, as authorized by the Field Supervisor outside the system
    end
```