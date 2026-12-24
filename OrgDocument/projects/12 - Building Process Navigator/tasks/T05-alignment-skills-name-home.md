# T05: edps-domain-alignentities and edps-model-integration name a class's home

**Task ID**: T05  
**Phase**: Phase 0 - Entity Placement Fixes  
**Priority**: P2-Medium  
**Estimated Effort**: 0.5 day  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-23  
**Last Updated**: 2026-12-23

## Description

Neither skill says which model a new class belongs to ([entity placement feedback](../artifacts/Source%20Materials/EDPS%20skills%20feedback%20entity%20placement.md), open point 3).

## Objectives

- Every proposed class carries a home model, or is marked as organization master data

## Detailed Requirements

- **FR-05.1**: `edps-domain-alignentities` proposals and `edps-model-integration` integration points get a home field with its reason (which controls use it)
- **FR-05.2**: Their hand-off to `edps-orgmodel-update` passes the home on

## Acceptance Criteria

- [x] Each skill's output example shows a home or master data mark for a new class
- [x] No skill file (`.github/skills/`) mentions this project, its tasks or its change records

## Dependencies

- T01

## Result

edps-domain-alignentities 1.2.0 (`placement` on new entities: home, master data, used by, rationale) and edps-model-integration 1.2.0 (`target.home`, `master_data`, `used_by` on entity integration points), with the output templates.
