# T03: Metadata reads the exposed table and retires carry-down exclusions

**Task ID**: T03  
**Phase**: Phase 0 - Entity Placement Fixes  
**Priority**: P2-Medium  
**Estimated Effort**: 1 day  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-23  
**Last Updated**: 2026-12-23

## Description

`build_metadata.py` still reads `Carry-Down Exclusions` into `carry_down_exclusions` and does not read `Exposed from Sub-Domains` ([entity placement feedback](../artifacts/Source%20Materials/EDPS%20skills%20feedback%20entity%20placement.md), open point 4).

## Objectives

- Schema 1.5 records each model's exposed classes and drops carry-down exclusions

## Detailed Requirements

- **FR-03.1**: `domain_exposed` (or similar) per `domain-model.md`: class, home folder, reason
- **FR-03.2**: `carry_down_exclusions` is no longer written; 1.4 files that have it still validate (decision D4)
- **TR-03.1**: `metadata_schema.py`, `hierarchy-metadata-schema.md` and `build-refresh.md` updated with tests

## Acceptance Criteria

- [ ] Refreshing orgModel 01, 02 and 03 writes valid 1.5 metadata
- [ ] A 1.4 file with exclusions still validates
- [ ] No skill file (`.github/skills/`) mentions this project, its tasks or its change records

## Dependencies

- T02
