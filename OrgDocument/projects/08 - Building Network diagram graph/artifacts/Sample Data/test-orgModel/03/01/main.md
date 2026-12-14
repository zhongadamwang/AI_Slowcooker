# 01 - eService Express Operations Boundary

**Level**: 1  
**Parent Process**: [03 - Cementing Service Operations](../main.md)  
**Archetype**: standard  
**Last Updated**: 2026-11-28
**Status**: Draft
**Decomposed From**: `EServiceExpressOperations` (type: control)

## System Boundary

- **Boundary ID**: `BND-00-eServiceExpressOperations`
- **Boundary Type**: `software`
- **Rationale**: Declared by the project owner on 2026-11-24. The boundary covers eService Express and the SCM Control System (HMI, SCMDC/Data Collector, PLC, WITS box), which are all software or control-system components. The Job Supervisor, Field Operator and Pason/NOV interact with it from outside. The ID was issued when this process was a root and is kept because IDs are permanent; since 2026-11-26 the boundary is a Level 1 child of 03 - Cementing Service Operations.
- **Hierarchy Path**: `01`
- **Parent Boundary ID**: `BND-00-CementingServiceOperations`
- **Corresponds To Participant**: `EServiceExpressOperations` (control-type, decomposed per HV-1 in parent's collaboration.md)

## Navigation

**Breadcrumb**: [Cementing Service Operations](../main.md) › eService Express Operations Boundary

**Parent Process**: [03 - Cementing Service Operations](../main.md)

**Sub-Processes**: [01 - eService Express Boundary](01/main.md), [02 - SCM Control System Boundary](02/main.md)

## Business Model Overview
Top-level process model for the eService Express recipe-package process. The first release sends the supervisor-confirmed job recipe outbound from eService Express to SCMDC, the SCM Control System that includes the HMI, PLC, and WITS box. The Job Supervisor reviews, confirms, and locks the package. The Field Operator, or an authorized Job Supervisor, views and confirms the recipe on the HMI and edits permitted values before pumping; when the package cannot be used, the Field Supervisor authorizes manual HMI operation. Return of HMI edits, actual volumes, history, and delivery status are later-release capabilities.

## Requirements Source
See [the project source materials index](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Source%20Materials/main.md). The PRJ-01 requirements v2.0 (R-001 to R-094), the [exchange contract v1](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Analysis/exchange-contract-v1.md) (REQ-CHG-011, 2026-11-28) and the answered integration decision questionnaire (decisions Q1–Q9, dated 2026-11-18) are the sources for the outbound first-release recipe exchange.

## Process Scope
The model covers the outbound first-release exchange of a confirmed recipe package: supervisor review, pressure, required-field and capacity validation, unit target shares, confirmation and lock as a new revision, publication to SCMDC with expected counts and a completion marker, eService-supplied WITS configuration, HMI display and operator confirmation with permitted pre-pump edits, and the manual HMI fallback. Unit assignment and reconnect behavior are deferred (SCOPE-CHG-001). SCMDC-side WITS processing, HMI safety control, and the later-release return path are outside this scope.

## Business Context
Recipes are prepared and confirmed in eService Express and used in the field through the HMI of the SCM Control System. Business-model details beyond this exchange are not yet defined.

eService Express is the field application on the unit's computer. A supervisor pins one current job, completes Job Set Up (Crew, Units, WITS), monitors the job, enters Billing quantities, records Change Requests and finishes the Post Job report. eService, the office application, shares the same job data and moves the job status; Ready (after Pumping Completed) and Transmitted jobs are read-only, and InProgress is deprecated from this scope. The recipe exchange adds the statuses Pending (11), Confirmed (12), Started (18) and (later phase) Pumping Completed (19). SCMDC already reads each job's WITS flags from this data. The recipe exchange adds package review, confirmation and lock to this existing flow. See the [as-built baseline](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Analysis/eservice-express-baseline.md).

## Key Stakeholders
Job Supervisor, Field Operator, and the SCMDC, Controls, and Operations owners named in the decision questionnaire. Pason/NOV is an external recipient of WITS data. A full stakeholder analysis is in the project's w5h analysis.

## Process Flow
See [process.md](process.md) for the outbound first-release process flow.

## Collaborations
See [collaboration.md](collaboration.md) for participant interactions.

## Domain Model
See [domain-model.md](domain-model.md) for domain concepts and [vocabulary.md](vocabulary.md) for canonical terms.

## Use Cases
See [use-case-model.md](use-case-model.md) for the boundary's actors and use cases, and [use-case-scripts/main.md](use-case-scripts/main.md) for the detailed scenarios.

## UI Model
See [ui-model.md](ui-model.md) for the two UI concepts (Job Set Up Units and WITS, Recipe Package Workspace). Their prototype is in the project's [UI Prototype](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/UI%20Prototype/main.md). HMI screens are not modeled yet.

## Sub-Processes

| Sub-Process | Collaboration | Process Flow | Domain Model |
|-------------|--------------|--------------|-------------|
| [01 - eService Express Boundary](01/main.md) | [diagram](01/collaboration.md) | [flow](01/process.md) | [model](01/domain-model.md) |
| [02 - SCM Control System Boundary](02/main.md) | [diagram](02/collaboration.md) | [flow](02/process.md) | [model](02/domain-model.md) |

The eService Express and SCM Control System sub-boundaries are the two systems in this boundary. The [RecipeWorkflow Boundary](01/01/main.md) is nested under eService Express.

See the [Process Hierarchy Index](../hierarchy-index.md) for the full tree and statistics.

## Test Coverage
See [test-case-list.md](test-case-list.md) for process-level test coverage.

## Folder Contents
- [`test-cases/main.md`](test-cases/main.md) — Purpose and contents of the individual test-case folder