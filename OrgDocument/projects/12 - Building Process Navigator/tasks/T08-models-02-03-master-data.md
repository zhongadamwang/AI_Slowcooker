# T08: Review orgModel 02 and 03 for master data

**Task ID**: T08  
**Phase**: Phase 0 - Entity Placement Fixes  
**Priority**: P2-Medium  
**Estimated Effort**: 0.5 day  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-23  
**Last Updated**: 2026-12-23

## Description

Models 02 and 03 pass HE-3 to HE-5 but mark no master data. Their shared classes may need the `Organization` owner.

## Objectives

- Each shared root class of 02 and 03 is either master data or has a recorded reason not to be

## Detailed Requirements

- **FR-08.1**: List each root class used by more than one stage, propose master data, owner confirms
- **FR-08.2**: Apply with T02's script and refresh the map

## Acceptance Criteria

- [ ] 02 and 03 pass HC and HE in strict mode after the change
- [ ] Owner confirmation recorded in CHG-001 or a new change record

## Dependencies

- T02
