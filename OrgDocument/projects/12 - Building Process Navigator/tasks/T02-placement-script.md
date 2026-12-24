# T02: edps-hierarchy-management moves classes to their home

**Task ID**: T02  
**Phase**: Phase 0 - Entity Placement Fixes  
**Priority**: P1-High  
**Estimated Effort**: 2-3 days  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-23  
**Last Updated**: 2026-12-23

## Description

Nothing moves classes when a control is decomposed, and fixing an existing tree by hand is slow ([entity placement feedback](../artifacts/Source%20Materials/EDPS%20skills%20feedback%20entity%20placement.md), open point 4). Model 01 was migrated with a one-off script; the skill needs a supported tool.

## Objectives

- A `place_classes.py` script previews and applies the entity placement rule for one process
- The decomposition workflow in SKILL.md runs it after a control is decomposed

## Detailed Requirements

- **FR-02.1**: Preview (default) lists, per model, the classes it defines, references, exposes and the relationships it states; `--apply` writes them
- **FR-02.2**: Homes come from `check_decomposition_coverage.py`'s placement; a suggested home (`*`) needs `--home Class=folder` to confirm it
- **FR-02.3**: Attributes of every copy are merged into the home; relationships are stated once (master data relationships in the using class's home); the models a relationship leaves get a line under Relationships to Other Models; actor and other non-business classes are untouched
- **TR-02.1**: Running it twice gives the same files; unit tests on the edps-hierarchy-management fixtures

## Acceptance Criteria

- [x] On a copy of model 01 as it was before the migration, `--apply` gives a tree that passes HC and HE in strict mode
- [x] Re-running on the current orgModel changes nothing
- [x] No skill file (`.github/skills/`) mentions this project, its tasks or its change records

## Dependencies

- None

## Result

`place_classes.py` (preview, `--apply`, `--home`, `--master`, `--accept-suggested`, `--diff`) with 5 tests. On orgModel 01 as it was before the migration it reproduced a tree passing HC and HE in strict mode once the two collaboration edits it reports as MANUAL were made; a second run changes nothing, and it changes nothing on orgModel 01, 02 and 03. edps-hierarchy-management 2.1.0.
