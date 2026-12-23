# T07: model-validatealignment resolves master data and other homes

**Task ID**: T07  
**Phase**: Phase 0 - Entity Placement Fixes  
**Priority**: P2-Medium  
**Estimated Effort**: 1-2 days  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-23  
**Last Updated**: 2026-12-23

## Description

A UI model entry resolves its domain entities only in its own boundary, so a screen spanning sub-domains cannot name a class with its home ([entity placement feedback](../artifacts/Source%20Materials/EDPS%20skills%20feedback%20entity%20placement.md), open point 6).

## Objectives

- `domain_entity_refs` resolve against the own boundary, organization master data, and explicitly qualified homes

## Detailed Requirements

- **FR-07.1**: Master data classes of the process root resolve from any boundary
- **FR-07.2**: A qualified reference `<model folder>:<Class>` (decision D3) resolves against that model's domain model
- **TR-07.1**: Contract document, validator and fixtures updated

## Acceptance Criteria

- [ ] Fixtures cover a master data reference, a qualified reference and an unresolved one
- [ ] No skill file (`.github/skills/`) mentions this project, its tasks or its change records

## Dependencies

- None
