# 02 - SCM Control System Boundary

**Level**: 2  
**Parent Process**: [eService Express Operations Boundary](../main.md)  
**Status**: Draft  
**Last Updated**: 2026-11-27  
**Decomposed From**: `SCMControlSystem` (type: control)

## System Boundary

- **Boundary ID**: `BND-02-SCMControlSystem`
- **Boundary Type**: `software`
- **Rationale**: Declared by the project owner on 2026-11-27. The SCM Control System covers the SCMDC/Data Collector application and its interface, the PLC and the WITS box that deliver the confirmed recipe to the HMI and WITS data to Pason/NOV. See the [cross-model alignment contract](../../../../../.github/skills/edps/model-validatealignment/references/cross-model-alignment-contract.md#21-explicit-declaration-never-inferred).
- **Hierarchy Path**: `01/02`
- **Parent Boundary ID**: `BND-00-eServiceExpressOperations`
- **Corresponds To Participant**: `SCMControlSystem` (control-type, decomposed per HV-1 in the parent collaboration)

## Navigation

**Breadcrumb**: [Cementing Service Operations](../../main.md) › [eService Express Operations Boundary](../main.md) › SCM Control System Boundary

**Parent Process**: [eService Express Operations Boundary](../main.md)

**Sub-Processes**: None

## Overview

This Level 2 boundary is the SCM Control System side of the recipe package exchange. SCMDC reads the locked package and WITS selections from the JobProcedure table. The Data Collector transfers job and step values through the PLC to the HMI and sets up the WITS box, which sends WITS data to Pason/NOV. The SCMDC Interface and the Data Collector are the interface and transfer workflow of the same SCMDC application. The participants are logical roles from the accepted D-002 model. Physical co-location, interfaces and HMI safety behavior are not verified here.

## Participant Summary

| Participant | Type | Role |
|-------------|------|------|
| SCM Control Processing | actor | Parent control requesting the package load |
| JobProcedure Package | actor | Shared table holding the locked package and WITS selections |
| HMI | actor | Receives the confirmed recipe for the Field Operator |
| Pason / NOV | actor | Receives outbound WITS data |
| SCMDC Interface | boundary | Reads the package and hands it to the Data Collector |
| WITS Box | boundary | Sends WITS data to Pason/NOV |
| Data Collector | control | Transfers values to the PLC and sets up the WITS box |
| PLC | entity | Holds unit and step values and makes the recipe available |

## Boundary Rules Applied

| Rule | Status |
|------|--------|
| VR-1: Single External Interface | Compliant: only the SCM Control Processing actor sends into the boundary |
| VR-2: Boundary-First Reception | Compliant: the SCMDC Interface is the first recipient |
| VR-3: Control-Only Decomposition | Compliant: no participant has been decomposed |

## Decomposition Status

| Participant | Type | Decomposition Status |
|-------------|------|---------------------|
| Data Collector | control | Available |

## Sub-Processes

None.

## Key Documents

- [Collaboration Diagram](collaboration.md)
- [Process Flow](process.md)
- [Domain Model](domain-model.md)
- [Hierarchy Index](../../hierarchy-index.md)

## Related Changes

Created on 2026-11-27 when the eService Express Operations boundary was split into its eService Express and SCM Control System sub-boundaries. Its participants and interactions previously appeared directly in the Level 1 collaboration. Requirements, release scope, and existing boundary and use-case IDs are unchanged. No use-case or UI model has been generated for this boundary yet, and HMI screens remain unmodeled.
