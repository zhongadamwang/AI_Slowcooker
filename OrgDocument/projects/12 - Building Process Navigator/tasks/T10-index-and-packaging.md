# T10: Fix INDEX.md path and package without caches

**Task ID**: T10  
**Phase**: Phase 0 - Entity Placement Fixes  
**Priority**: P3-Low  
**Estimated Effort**: 0.5 day  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-23  
**Last Updated**: 2026-12-23

## Description

`INDEX.md` line 265 links to skill-creator with an absolute Windows path; `package_skill.py` packs `__pycache__` files ([entity placement feedback](../artifacts/Source%20Materials/EDPS%20skills%20feedback%20entity%20placement.md), other issues).

## Objectives

- Links are relative; packages contain no compiled files

## Detailed Requirements

- **FR-10.1**: Relative link in `INDEX.md`
- **FR-10.2**: `package_skill.py` skips `__pycache__/` and `*.pyc`

## Acceptance Criteria

- [x] A packaged skill contains no `.pyc`
- [x] No skill file (`.github/skills/`) mentions this project, its tasks or its change records

## Dependencies

- None

## Result

INDEX.md links to skill-creator relatively; `package_skill.py` skips `__pycache__` and `.pyc` (checked on edps-hierarchy-validation: 14 files, 8 packed, none compiled; the packager itself needs PyYAML, not installed here).
