# T01: edps-documentation-automation writes self-contained domain models

**Task ID**: T01  
**Phase**: Phase 0 - Entity Placement Fixes  
**Priority**: P1-High  
**Estimated Effort**: 1 day  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-23  
**Last Updated**: 2026-12-23

## Description

Step 6 still tells the writer to copy a decomposed control's classes into the child and keep them in the parent; only a 'Superseded' note warns against it. New sub-models are therefore still written the old way ([entity placement feedback](../artifacts/Source%20Materials/EDPS%20skills%20feedback%20entity%20placement.md), open point 1).

## Objectives

- Step 6 describes moving classes into their home and referencing them by name elsewhere
- The domain-model template has an `Exposed from Sub-Domains` table and no `Carry-Down Exclusions` section
- Organization master data is referenced by name at any level and never redefined

## Detailed Requirements

- **FR-01.1**: Rewrite Step 6 text, template and checklist to the entity placement rule, including organization master data
- **FR-01.2**: Update the `domain-model.md` row of the output table (line 54) and remove the superseded note once the text follows the rule
- **TR-01.1**: The checklist names HE-3, HE-4 and HE-5 as the checks a written model must pass

## Acceptance Criteria

- [x] No text in the skill tells the writer to copy a class or add a Carry-Down Exclusions table
- [x] A model written from the template for a fixture decomposition passes `check_decomposition_coverage.py` HE-3 to HE-5
- [x] No skill file (`.github/skills/`) mentions this project, its tasks or its change records

## Dependencies

- None

## Result

Step 6, its template, the output table, the description and the checklist follow the entity placement rule, with organization master data and the move-not-copy rule; the superseded note is gone. A walkthrough on a copy of orgModel 01 following the rule passed HE-3 to HE-5. edps-documentation-automation 1.3.0.
