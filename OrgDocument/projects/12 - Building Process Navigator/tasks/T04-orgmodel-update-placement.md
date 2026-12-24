# T04: edps-orgmodel-update puts new classes in their home

**Task ID**: T04  
**Phase**: Phase 0 - Entity Placement Fixes  
**Priority**: P1-High  
**Estimated Effort**: 1-2 days  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-23  
**Last Updated**: 2026-12-23

## Description

`edps-orgmodel-update` edits only the process root, so a new class enters at the top instead of in its home ([entity placement feedback](../artifacts/Source%20Materials/EDPS%20skills%20feedback%20entity%20placement.md), open point 2).

## Objectives

- A class added by an accepted change is defined in its home model, at any level

## Detailed Requirements

- **FR-04.1**: The skill may edit a sub-model's `domain-model.md` and `collaboration.md` for class placement; other sub-model documents stay out of scope
- **FR-04.2**: A shared class used across stages is added as organization master data (`Organization` owner) at the root
- **FR-04.3**: The superseded carry-down text and note are replaced by the rule; after writing, HE-3 to HE-5 findings are reported like HE-1 and HE-2

## Acceptance Criteria

- [x] A walkthrough on a fixture adds a stage class to a sub-model and a shared class as master data, both passing HE-3 to HE-5
- [x] No skill file (`.github/skills/`) mentions this project, its tasks or its change records

## Dependencies

- T01
- T02

## Result

edps-orgmodel-update 1.3.0: Class Placement section, a guard exception for targeted class placement in hierarchy-managed folders, a Home column in pending-orgmodel-updates.md, and HE-3 to HE-5 in its checks. Walkthrough on a copy of orgModel 01: a stage class in 05/02 and a master data class at the root both pass HE-3 to HE-5 in strict mode.
