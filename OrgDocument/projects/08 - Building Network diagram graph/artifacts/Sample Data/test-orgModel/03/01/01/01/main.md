# 01 - RecipeWorkflow Boundary

**Level**: 3  
**Parent Process**: [eService Express Boundary](../main.md)  
**Status**: Draft  
**Last Updated**: 2026-11-27
**Decomposed From**: `RecipeWorkflow` (type: control)

## System Boundary

- **Boundary ID**: `BND-01-RecipeWorkflow`
- **Boundary Type**: `software`
- **Rationale**: Declared by the project owner on 2026-11-24. This boundary is the eService Express recipe package workflow (review, confirm and lock, publish), which is software. See the [cross-model alignment contract](../../../../../../.github/skills/edps/model-validatealignment/references/cross-model-alignment-contract.md) Section 2.1.
- **Hierarchy Path**: `01/01/01`
- **Parent Boundary ID**: `BND-02-EServiceExpress`
- **Corresponds To Participant**: `RecipeWorkflow` (control-type, decomposed per HV-1 in parent's collaboration.md)

## Navigation

**Breadcrumb**: [Cementing Service Operations](../../../main.md) › [eService Express Operations Boundary](../../main.md) › [eService Express Boundary](../main.md) › RecipeWorkflow Boundary

**Parent Process**: [eService Express Boundary](../main.md)

**Sub-Processes**: [01 - Package Coordinator Boundary](01/main.md)

## Overview

This Level 3 boundary details the recipe package workflow inside eService Express: reviewing job and procedure data, confirming and locking the latest revision, and publishing the confirmed package with selected WITS configuration. The [Package Coordinator child](01/main.md) refines these operations. The internal components are conceptual, inferred from the parent collaboration, and are not verified implementation details.

## Participant Summary

| Participant | Type | Role |
|-------------|------|------|
| Recipe Package Workflow | actor | Initiates package review or confirmation |
| SCMDC Interface | actor | Reads the saved package and WITS selections |
| Recipe Workflow API | boundary | Accepts workflow requests and returns results |
| Package Coordinator | control | Coordinates review, confirmation, publication and unlock |

## Boundary Rules Applied

| Rule | Status |
|------|--------|
| VR-1: Single External Interface | Compliant: only the Recipe Package Workflow actor sends into this boundary |
| VR-2: Boundary-First Reception | Compliant: Workflow API is the first recipient |
| VR-3: Control-Only Decomposition | Compliant: the Package Coordinator is a control |

## Decomposition Status

| Participant | Type | Decomposition Status |
|-------------|------|---------------------|
| Package Coordinator | control | Decomposed into [01 - Package Coordinator Boundary](01/main.md) |

## Sub-Processes

| Sub-Process | Collaboration | Process Flow | Domain Model |
|-------------|--------------|--------------|-------------|
| [01 - Package Coordinator Boundary](01/main.md) | [diagram](01/collaboration.md) | [flow](01/process.md) | [model](01/domain-model.md) |

## Key Documents

- [Collaboration Diagram](collaboration.md)
- [Process Flow](process.md)
- [Domain Model](domain-model.md)
- [Use-Case Model](use-case-model.md)

## Related Changes

Reflects the accepted PRJ-01 collaboration boundary and naming decisions Q1–Q2. Physical interfaces and implementation behavior remain unverified. On 2026-11-27 the boundary moved under the [eService Express Boundary](../main.md) and became Level 3. Its boundary ID, content and use-case IDs are unchanged.
