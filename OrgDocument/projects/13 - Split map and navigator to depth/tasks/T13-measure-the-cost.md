# T13 - Measure the rebuild cost against a full rebuild

**Task ID**: T13  
**Phase**: Phase 5 - Verify and Release  
**Priority**: P1-High  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.3–0.6 h)  
**Status**: Complete  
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

- [x] A report gives time, files and bytes rewritten for both builds on both orgModels ([rebuild-cost.md](../artifacts/Testing/rebuild-cost.md); three orgModels)
- [x] The KPIs in goals.md have measured values

## Result

- One leaf change: per level writes only that level's data file and the build state; bytes written 36 KB / 12 KB / 13 KB against 0.40 / 3.2 / 9.8 MB; git diff about 3 KB against 0.5 / 6.1 / 19.4 MB; rebuild 0.07 / 0.11 / 0.29 s against 0.10 / 0.32 / 0.99 s (14 / 400 / 1,210 models)
- Three KPIs met, build time at scale mostly met (it still grows, much more slowly)
- Found and fixed while measuring: organization relationship ids depended on which processes were read (spurious rewrites of five levels; ids now name their process; test: an incremental build ends as a full build); `level_data` re-indexed the whole document per level (indexed once); the build scanned the whole folder each run (now only the processes read)
- Costs more: the folder is larger in total (each level has its own page files) and the first build of a large orgModel is slower (2.2 s against 0.9 s at 1,210 models)

## Dependencies

- T05 (Build only the pages whose inputs changed)
