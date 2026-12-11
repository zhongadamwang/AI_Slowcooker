# Collaboration — eService Express Operations

## Purpose
Describe the participants, boundaries, and interactions involved in the eService Express recipe-package process.

## Model Status
Project-derived model updated from the answered PRJ-01 integration decision questionnaire. The respondent marked the requirements baseline approved and the integration plan accepted; the model remains conceptual, and physical deployment/interface behavior is not verified.

## Scope and Traceability
**Source Requirements**: [R-001]–[R-007], [R-024]–[R-027], [R-031]–[R-032], [R-039], [R-052], [R-054], [R-056], [R-058].

The outbound first-release interaction is modeled in the [PRJ-01 collaboration diagrams](../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Analysis/collaboration-diagrams.md#system-collaboration), diagram D-002. The corresponding requirements are R-001–R-007, R-024–R-027, R-031–R-032, R-039, R-052, R-054, R-056 and R-058. Boundary and naming decisions come from [answered integration decisions Q1–Q2](../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Source%20Materials/integration-decision-questionnaire-answered.md#q2--vr-1-collaboration-boundary).

## Participants and Boundaries
- **Job Supervisor** — selects and reviews the job, confirms the package in eService Express, and may perform the Field Operator's HMI responsibilities with approval authority.
- **eService Express** — its boundary contains the UI, recipe workflow and job record; it locks the latest confirmed revision and publishes the package with expected counts, completion marker and selected WITS configuration.
- **SCM Control System** — the logical boundary contains the HMI, SCMDC/Data Collector application and interface, PLC, and WITS box. The questionnaire describes SCMDC as an application on the Toughbook host where eServiceExpress resides; physical co-location and interface deployment are not independently verified here.
- **Field Operator** — views the recipe and may edit supported values before pumping. The Job Supervisor may perform this role with approval authority and remains responsible for comparing the received package with the confirmed package.
- **Pason/NOV** — receives outbound WITS data from the WITS box; downstream WITS processing is outside this integration.

The updated D-002 diagram separates the eService Express and SCM Control System boundaries. The Job Supervisor is the external actor entering eService Express; the Field Operator (or an authorized Job Supervisor acting in that role) is the single external actor entering the SCM Control System through the HMI. eService-to-SCMDC exchange is system-to-system, and Pason/NOV only receives outbound WITS data. This structure satisfies VR-1 in the current diagram; revalidate after any participant or boundary changes.

SCMDC Interface and Data Collector in D-002 are the interface and transfer workflow of the same SCMDC application, not separate applications. VR-1 counts distinct external actor-type senders into each boundary, not the number of interface participants; calls between system control/interface participants do not add an external actor. The broader bidirectional capability described in Q2 does not add HMI-to-eService return to release 1.

## Interaction Summary
The supervisor reviews and confirms a package in eService Express. The workflow locks the latest confirmed revision and publishes it, with expected counts, a completion marker and selected WITS configuration, through the SCMDC interface. SCMDC transfers job and step values through the PLC to the HMI and applies the eService WITS selections to the WITS box. The field operator, or the supervisor acting in that role, views and may edit permitted values before pumping. The supervisor acting in that role compares the received package with the confirmed package. The WITS box sends WITS data to Pason/NOV. HMI edits do not return to eService in release 1. Interrupted transfers require a supervisor-initiated manual retry; the retry control path is not specified.

## Open Design Items
Transport, retry controls, atomicity, screen layout, PLC mapping, measured capacity/performance and HMI safety/trip behavior remain outside the modeled detail. The accepted boundary decision is reflected in D-002 and passes VR-1 at the current diagram level; physical interfaces and implementation behavior remain subject to technical validation.

## Interaction Diagram

The following Level 0 collaboration is based on PRJ-01 diagram D-002. The `RecipeWorkflow` control is decomposed into [RecipeWorkflow Boundary](01-RecipeWorkflowBoundary/collaboration.md).

```mermaid
sequenceDiagram
    %% Stereotypes: Supervisor=actor, FieldOperator=actor, PasonNOV=actor | eServiceUI=boundary, RecipeWorkflow=control, JobRecord=entity | HMI=boundary, SCMDCInterface=boundary, WITSBox=boundary, DataCollector=control, PLC=entity
    participant Supervisor as "Job Supervisor"
    participant FieldOperator as "Field Operator (or authorized Job Supervisor)"
    participant PasonNOV as "Pason / NOV"

    %% Boundary: eService Express
    box "eService Express"
        participant eServiceUI as "eService Express UI"
        participant RecipeWorkflow as "Recipe Package Workflow"
        %% decomposed: RecipeWorkflow → 01-RecipeWorkflowBoundary/collaboration.md
        participant JobRecord as "Job Record"
    end

    %% Boundary: SCM Control System
    box "SCM Control System"
        participant HMI as "HMI"
        participant SCMDCInterface as "SCMDC Interface"
        participant WITSBox as "WITS Box"
        participant DataCollector as "Data Collector"
        participant PLC as "PLC"
    end

    Supervisor->>eServiceUI: Select job and review procedure
    eServiceUI->>RecipeWorkflow: Load package for review
    RecipeWorkflow->>JobRecord: Read current job and ordered steps
    JobRecord-->>RecipeWorkflow: Return job data and recipe steps
    RecipeWorkflow-->>eServiceUI: Present reviewable package
    Supervisor->>eServiceUI: Confirm package
    eServiceUI->>RecipeWorkflow: Confirm before lock
    RecipeWorkflow->>JobRecord: Lock latest confirmed revision
    RecipeWorkflow->>SCMDCInterface: Publish confirmed package and eService WITS selections
    SCMDCInterface->>DataCollector: Deliver locked package
    DataCollector->>PLC: Transfer job and step values
    DataCollector->>WITSBox: Apply eService WITS selections
    PLC->>HMI: Make confirmed recipe available
    FieldOperator->>HMI: View recipe
    FieldOperator->>HMI: Edit permitted values before pumping
    FieldOperator->>HMI: Supervisor in this role compares received and confirmed packages
    WITSBox->>PasonNOV: Send WITS data
    Note over FieldOperator,HMI: Job Supervisor may fulfill the Field Operator role with approval authority
    Note over SCMDCInterface,DataCollector: Interface and workflow of the same SCMDC application, no human UI
    Note over HMI,RecipeWorkflow: HMI edits do not return to eService in release 1
    opt Transfer interrupted
        Note over Supervisor,DataCollector: Supervisor manually retries, retry control path is not specified
    end
```