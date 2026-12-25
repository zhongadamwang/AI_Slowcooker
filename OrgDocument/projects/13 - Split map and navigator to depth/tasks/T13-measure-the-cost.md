# T13 - Measure the rebuild cost against a full rebuild

**Task ID**: T13  
**Phase**: Phase 5 - Verify and Release  
**Priority**: P1-High  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.3–0.6 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

Measure build time, pages and bytes rewritten, and the refresh steps, for a one-model change on this orgModel and on a generated large orgModel, against today's full rebuild.

## Objectives

- Show the saving with numbers

## Detailed Requirements

Covers R-001, R-003, R-026 (goals SC-004).

- **FR-13.1**: Baseline: today's full rebuild
- **FR-13.2**: Same change with the incremental build
- **FR-13.3**: A generated orgModel with many models
- **FR-13.4**: Results in artifacts/Testing

## Acceptance Criteria

- [ ] A report gives time, files and bytes rewritten for both builds on both orgModels
- [ ] The KPIs in goals.md have measured values

## Dependencies

- T05 (Build only the pages whose inputs changed)
