# 01 - eService Express Boundary

**Level**: 2  
**Parent Process**: [eService Express Operations Boundary](../main.md)  
**Status**: Draft  
**Last Updated**: 2026-11-27  
**Decomposed From**: `EServiceExpress` (type: control)

## System Boundary

- **Boundary ID**: `BND-02-EServiceExpress`
- **Boundary Type**: `software`
- **Rationale**: Declared by the project owner on 2026-11-27. eService Express is the field application on the unit's computer where the supervisor reviews, confirms, locks and unlocks the recipe package. See the [cross-model alignment contract](../../../../../.github/skills/edps/model-validatealignment/references/cross-model-alignment-contract.md#21-explicit-declaration-never-inferred).
- **Hierarchy Path**: `01/01`
- **Parent Boundary ID**: `BND-00-eServiceExpressOperations`
- **Corresponds To Participant**: `EServiceExpress` (control-type, decomposed per HV-1 in the parent collaboration)

## Navigation

**Breadcrumb**: [Cementing Service Operations](../../main.md) › [eService Express Operations Boundary](../main.md) › eService Express Boundary

**Parent Process**: [eService Express Operations Boundary](../main.md)

**Sub-Processes**: [01 - RecipeWorkflow Boundary](01/main.md)

## Overview

This Level 2 boundary is the eService Express side of the recipe package exchange. It receives package review, confirmation, lock and unlock requests from the eService Express UI. It reads and updates the job record and saves the locked package with expected counts, a completion marker and WITS selections to the JobProcedure table that SCMDC reads. The recipe package workflow is refined in the [RecipeWorkflow Boundary](01/main.md). The internal participants are logical roles inferred from the parent collaboration, not verified implementation components.

## Participant Summary

| Participant | Type | Role |
|-------------|------|------|
| eService Express Application | actor | Parent control requesting a package operation |
| JobProcedure Package | actor | Shared table that receives the locked package for SCMDC to read |
| eService Express Service Interface | boundary | Accepts package requests and returns their result |
| Recipe Package Workflow | control | Reviews, confirms, locks, unlocks and saves the package |
| Job Record | entity | Job data, status and ordered recipe steps |

## Boundary Rules Applied

| Rule | Status |
|------|--------|
| VR-1: Single External Interface | Compliant: only the eService Express Application actor sends into the boundary |
| VR-2: Boundary-First Reception | Compliant: the eService Express Service Interface is the first recipient |
| VR-3: Control-Only Decomposition | Compliant: only the Recipe Package Workflow control is decomposed |

## Decomposition Status

| Participant | Type | Decomposition Status |
|-------------|------|---------------------|
| Recipe Package Workflow | control | Decomposed into [01 - RecipeWorkflow Boundary](01/main.md) |

## Sub-Processes

| Sub-Process | Collaboration | Process Flow | Domain Model |
|-------------|--------------|--------------|-------------|
| [01 - RecipeWorkflow Boundary](01/main.md) | [diagram](01/collaboration.md) | [flow](01/process.md) | [model](01/domain-model.md) |

## Key Documents

- [Collaboration Diagram](collaboration.md)
- [Process Flow](process.md)
- [Domain Model](domain-model.md)
- [Hierarchy Index](../../hierarchy-index.md)

## Related Changes

Created on 2026-11-27 when the eService Express Operations boundary was split into its eService Express and SCM Control System sub-boundaries. The RecipeWorkflow subtree moved here unchanged except for its level and paths. Requirements, release scope, and existing boundary and use-case IDs are unchanged. No use-case or UI model has been generated for this boundary yet.
