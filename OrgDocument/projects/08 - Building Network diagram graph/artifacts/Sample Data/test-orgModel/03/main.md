# 03 - Cementing Service Operations

**Level**: 0<br>
**Parent Process**: Root<br>
**Archetype**: standard<br>
**Last Updated**: 2026-11-26<br>
**Status**: Draft, derived from S19; role, unit-participation, and safety details require owner review.

## System Boundary

- **Boundary ID**: `BND-00-CementingServiceOperations`
- **Boundary Type**: `non-software`
- **Rationale**: Declared by the project owner on 2026-11-26. The boundary is the end-to-end cementing business process, which spans people, equipment, and several systems rather than one software system. The software components appear in the Level 1 boundary [eService Express Operations](01/main.md).
- **Hierarchy Path**: `.`
- **Parent Boundary ID**: none (root)

## Business Model Overview

The cementing-service lifecycle covers customer tendering, engineering design and bidding, program approval, job scheduling, Call Sheet preparation, field execution, monitoring, billing, and post-job reporting.

## Requirements Source

The primary source is the [End-to-end process document](../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Source%20Materials/End-to-end%20process.md) (S19), sanitized and traced in the [PRJ-01 requirements analysis](../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Analysis/requirements.md). These are source-derived process statements, not an approved enterprise requirements baseline.

## Process Scope

This model covers the lifecycle from invitation to bid through completed-job reporting. The detailed recipe exchange from eService Express to the SCM Control System is the Level 1 boundary [eService Express Operations](01/main.md), which decomposes the `EServiceExpressOperations` control of this model. PRJ-01's integration scope is unchanged.

## Key Stakeholders

Oil company, drilling company, cementing engineer, sales personnel, dispatcher, field supervisor, field operator, and the owners of eService Express, SCMDC, Controls, and Operations.

## Process Flow

See [process.md](process.md).

## Collaborations

See [collaboration.md](collaboration.md). Physical deployment and interface details are not validated by this model.

## Domain Model

See [domain-model.md](domain-model.md) and [vocabulary.md](vocabulary.md).

## Sub-Processes

| Sub-Process | Collaboration | Process Flow | Domain Model |
|-------------|--------------|--------------|-------------|
| [01 - eService Express Operations Boundary](01/main.md) | [diagram](01/collaboration.md) | [flow](01/process.md) | [model](01/domain-model.md) |

The sub-process has detailed supervisor review, recipe-package confirmation, outbound SCMDC transfer, HMI visibility, and WITS configuration, plus the use-case, UI, and RecipeWorkflow models. See the [Process Hierarchy Index](hierarchy-index.md) for the full tree and statistics.

## Test Coverage

See [test-case-list.md](test-case-list.md). All cases are planned only; no execution evidence is recorded.
