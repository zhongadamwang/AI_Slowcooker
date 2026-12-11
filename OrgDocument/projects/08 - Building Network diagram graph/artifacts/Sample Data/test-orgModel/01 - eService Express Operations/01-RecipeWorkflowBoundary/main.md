# RecipeWorkflow Boundary

**Level**: 1  
**Parent Process**: [01 - eService Express Operations](../main.md)  
**Status**: Draft  
**Last Updated**: 2026-11-19
**Decomposed From**: `RecipeWorkflow` (type: control)

## System Boundary

- **Boundary ID**: `BND-01-RecipeWorkflow`
- **Boundary Type**: `unknown` — **[ACTION REQUIRED]** confirm whether this boundary is `software` or `non-software`, then replace this line. See the [cross-model alignment contract](../../../../.github/skills/edps/model-validatealignment/references/cross-model-alignment-contract.md) Section 2.1.
- **Hierarchy Path**: `01-RecipeWorkflowBoundary`
- **Parent Boundary ID**: `none`
- **Corresponds To Participant**: `RecipeWorkflow` (control-type, decomposed per HV-1 in parent's collaboration.md)

## Navigation

**Breadcrumb**: [eService Express Operations](../main.md) › RecipeWorkflow Boundary

**Parent Process**: [01 - eService Express Operations](../main.md)

**Sub-Processes**: None

## Overview

This Level 1 boundary details the recipe package workflow inside eService Express: reviewing job and procedure data, confirming and locking the latest revision, and publishing the confirmed package with selected WITS configuration. The internal components are conceptual, inferred from the parent collaboration, and are not verified implementation details.

## Participant Summary

| Participant | Type | Role |
|-------------|------|------|
| Recipe Package Workflow | actor | Initiates package review or confirmation |
| SCMDC Interface | actor | Receives the outbound package and WITS selections |
| Recipe Workflow API | boundary | Accepts workflow requests and returns results |
| Package Coordinator | control | Routes review and confirmation operations |
| Package Review | control | Loads job and ordered procedure-step data |
| Revision Lock | control | Confirms and locks the latest confirmed revision |
| SCMDC Adapter | control | Sends the locked package and WITS selections outbound |
| Job and Package Data | entity | Logical representation of job, steps, and package state |

## Boundary Rules Applied

| Rule | Status |
|------|--------|
| VR-1: Single External Interface | Compliant: only the Recipe Package Workflow actor sends into this boundary |
| VR-2: Boundary-First Reception | Compliant: Workflow API is the first recipient |
| VR-3: Control-Only Decomposition | Compliant: the identified candidate is the Package Coordinator control |

## Decomposition Status

| Participant | Type | Decomposition Status |
|-------------|------|---------------------|
| Package Coordinator | control | Available; scale-management candidate |
| Package Review | control | Available |
| Revision Lock | control | Available |
| SCMDC Adapter | control | Available |

## Key Documents

- [Collaboration Diagram](collaboration.md)
- [Process Flow](process.md)
- [Domain Model](domain-model.md)

## Related Changes

Reflects the accepted PRJ-01 collaboration boundary and naming decisions Q1–Q2. Physical interfaces and implementation behavior remain unverified.
