# 01 - Package Coordinator Boundary

**Level**: 4  
**Parent Process**: [RecipeWorkflow Boundary](../main.md)  
**Status**: Draft  
**Last Updated**: 2026-11-27  
**Decomposed From**: `PackageCoord` (type: control)

## System Boundary

- **Boundary ID**: `BND-03-PackageCoord`
- **Boundary Type**: `unknown` — **[ACTION REQUIRED]** confirm whether this boundary is `software` or `non-software`. The owner chose to leave it unclassified during this restructuring; its type is not inferred from its parent. See the [cross-model alignment contract](../../../../../../../.github/skills/edps/model-validatealignment/references/cross-model-alignment-contract.md#21-explicit-declaration-never-inferred).
- **Hierarchy Path**: `01/01/01/01`
- **Parent Boundary ID**: `BND-01-RecipeWorkflow`
- **Corresponds To Participant**: `PackageCoord` (control-type, decomposed per HV-1 in the parent collaboration)

## Navigation

**Breadcrumb**: [Cementing Service Operations](../../../../main.md) › [eService Express Operations](../../../main.md) › [eService Express Boundary](../../main.md) › [RecipeWorkflow Boundary](../main.md) › Package Coordinator Boundary

**Parent Process**: [RecipeWorkflow Boundary](../main.md)

**Sub-Processes**: None

## Overview

This boundary refines package review, confirmation and lock, saving the confirmed package and WITS selections, and unlocking before the job starts. Its internal participants are logical roles from the existing RecipeWorkflow model, not verified implementation components or new physical stores.

## Participant Summary

| Participant | Type | Role |
|-------------|------|------|
| Package Coordinator | actor | Parent control requesting a package operation |
| SCMDC Interface | actor | Reads the package and WITS selections saved to JobProcedure |
| Package Coordinator Interface | boundary | Accepts a coordination request and returns its result |
| Coordination Logic | control | Routes review, confirmation and unlock |
| Package Review | control | Loads the job and ordered procedure steps |
| Revision Lock | control | Confirms, locks and unlocks the package revision |
| SCMDC Adapter | control | Saves the package and WITS selections to JobProcedure |
| Job and Package Data | entity | Logical job, step and package state |

## Boundary Rules Applied

| Rule | Status |
|------|--------|
| VR-1: Single External Interface | Only the Package Coordinator actor sends into the boundary |
| VR-2: Boundary-First Reception | The Package Coordinator Interface receives the request |
| VR-3: Control-Only Decomposition | No child control has been decomposed |

## Decomposition Status

| Participant | Type | Decomposition Status |
|-------------|------|---------------------|
| Coordination Logic | control | Available |
| Package Review | control | Available |
| Revision Lock | control | Available |
| SCMDC Adapter | control | Available |

## Sub-Processes

None.

## Key Documents

- [Collaboration Diagram](collaboration.md)
- [Process Flow](process.md)
- [Domain Model](domain-model.md)
- [Hierarchy Index](../../../../hierarchy-index.md)

## Related Changes

This is a structural refinement of the existing recipe workflow. Requirements, release scope, established boundary IDs and use-case IDs are unchanged. Boundary type confirmation and any use-case or UI modeling for this new boundary remain future work.
