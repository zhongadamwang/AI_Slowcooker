# 01 - eService Express Operations

**Level**: 0  
**Parent Process**: Root  
**Archetype**: standard  
**Last Updated**: 2026-11-19
**Status**: Draft

## Business Model Overview
Top-level process model for the eService Express recipe-package process. The first release sends the supervisor-confirmed job recipe outbound from eService Express to SCMDC, the SCM Control System that includes the HMI, PLC, and WITS box. The Job Supervisor reviews, confirms, and locks the package. The Field Operator, or an authorized Job Supervisor, views the recipe and edits permitted values on the HMI before pumping. Return of HMI edits, actual volumes, history, and delivery status are later-release capabilities.

## Requirements Source
See [the project source materials index](../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Source%20Materials/main.md). The PRJ-01 requirements (R-001 to R-063) and the answered integration decision questionnaire (decisions Q1–Q9, dated 2026-11-18) are the sources for the outbound first-release recipe exchange.

## Process Scope
The model covers the outbound first-release exchange of a confirmed recipe package: supervisor review, pressure and capacity validation, confirmation and lock, publication to SCMDC with expected counts and a completion marker, eService-supplied WITS configuration, and HMI display with permitted pre-pump edits. SCMDC-side WITS processing, HMI safety control, and the later-release return path are outside this scope.

## Business Context
Recipes are prepared and confirmed in eService Express and used in the field through the HMI of the SCM Control System. Business-model details beyond this exchange are not yet defined.

## Key Stakeholders
Job Supervisor, Field Operator, and the SCMDC, Controls, and Operations owners named in the decision questionnaire. Pason/NOV is an external recipient of WITS data. A full stakeholder analysis is in the project's w5h analysis.

## Process Flow
See [process.md](process.md) for the outbound first-release process flow.

## Collaborations
See [collaboration.md](collaboration.md) for participant interactions.

## Domain Model
See [domain-model.md](domain-model.md) for domain concepts and [vocabulary.md](vocabulary.md) for canonical terms.

## Sub-Processes

| Sub-Process | Collaboration | Process Flow | Domain Model |
|-------------|--------------|--------------|-------------|
| [01-RecipeWorkflowBoundary](01-RecipeWorkflowBoundary/main.md) | [diagram](01-RecipeWorkflowBoundary/collaboration.md) | [flow](01-RecipeWorkflowBoundary/process.md) | [model](01-RecipeWorkflowBoundary/domain-model.md) |

See the [Process Hierarchy Index](hierarchy-index.md) for the full tree and statistics.

## Test Coverage
See [test-case-list.md](test-case-list.md) for process-level test coverage.

## Folder Contents
- [`test-cases/main.md`](test-cases/main.md) — Purpose and contents of the individual test-case folder