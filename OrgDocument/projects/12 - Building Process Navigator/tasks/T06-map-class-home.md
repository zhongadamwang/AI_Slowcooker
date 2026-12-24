# T06: edps-org-model-map reads a class from its home and labels it correctly

**Task ID**: T06  
**Phase**: Phase 0 - Entity Placement Fixes  
**Priority**: P2-Medium  
**Estimated Effort**: 1 day  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-23  
**Last Updated**: 2026-12-23

## Description

The map looks up a class only in the entity's own model and its ancestors ([entity placement feedback](../artifacts/Source%20Materials/EDPS%20skills%20feedback%20entity%20placement.md), open point 5). Its related-class chip also says 'No business entity uses X yet' for classes that are defined but are not participants, such as CheckReport and UIPrototype.

## Objectives

- Properties always come from the class's home
- Chip cards describe defined classes correctly
- Master data entities are recognisable

## Detailed Requirements

- **FR-06.1**: Class lookup prefers the definition with members anywhere in the process, then the nearest name-only reference
- **FR-06.2**: A chip for a class defined in the process says where it is defined; only an undefined class keeps the 'not on the map yet' text
- **FR-06.3**: Entity cards (and optionally pills) show 'Organization master data' for entities owned by the Organization
- **TR-06.1**: Tests in test_build_map_data.py and test_map_page.py

## Acceptance Criteria

- [x] The real map shows CheckReport's chip as defined in 07
- [x] All map tests pass
- [x] No skill file (`.github/skills/`) mentions this project, its tasks or its change records

## Dependencies

- None

## Result

Map format 2.2 with `class_homes`; class lookup prefers a definition with members anywhere in the process; a related-class chip names where its class is defined; entities owned by the Organization show as organization master data. On the real map, CheckReport's chip says it is defined in Compliance and Validation. edps-org-model-map 2.7.0; 3 new tests.
