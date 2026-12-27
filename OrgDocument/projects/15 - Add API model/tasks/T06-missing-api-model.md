# T06 - Report a missing API model

**Task ID**: T06  
**Phase**: Phase 3 - Alignment Checks  
**Priority**: P1-High  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.3–0.5 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-26  
**Last Updated**: 2026-12-26

## Description

Fail the round when a boundary used by other systems has no API model, and never ask one of a boundary that needs none.

## Objectives

- Missing API models are reported, not silently skipped

## Detailed Requirements

Covers R-007, R-018 (goals SC-002, SC-003).

- **FR-06.1**: Decide from the use-case actors whether a boundary needs an API model
- **FR-06.2**: Report a missing one as a missing applicable model
- **FR-06.3**: A boundary used only by people, or not software, is not asked for one

## Acceptance Criteria

- [x] Tests for a needed and missing model, a needed and present one, and a boundary that needs none: A1, A2, A3 (no automated actor; non-software), a people-only boundary with no API model passes
- [x] The existing software-boundary-no-ui-required fixture keeps its expected status or is updated with the owner's agreement: updated as the owner agreed in D-1; it gains `collaboration.md` and a one-operation `api-model.json`/`.md` for its automated scheduler and still passes; scenario, fixture notes and the contract's fixture list say so

## Dependencies

- T04 (Check API model references in the alignment round)
