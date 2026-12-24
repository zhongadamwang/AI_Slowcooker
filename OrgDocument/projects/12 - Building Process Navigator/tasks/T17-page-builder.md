# T17 - Assemble the single-page navigator

**Task ID**: T17  
**Phase**: Phase 3 - The Page  
**Priority**: P0-Critical  
**Estimated Effort**: 1.67 person-days (PERT 1/1.5/3, confidence 84%)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-24  
**Last Updated**: 2026-12-24

## Description

Build one self-contained HTML page from the scene data and the assets, like the map's build_map_page.py: data, script, styles and SVG inlined, opened from disk with no server. Default output beside the map, in OrgDocument/orgModel/.

## Objectives

- One command turns the orgModel into the navigator page

## Detailed Requirements

Covers R-016 (goals SC-004).

- **FR-17.1**: `build_navigator_page.py --out <file>`, with a refresh option that rebuilds the data first
- **FR-17.2**: No network request when the page opens
- **FR-17.3**: Page shell with process picker and empty stage

## Acceptance Criteria

- [ ] The built page opens from file:// and lists every process
- [ ] The page makes no network request

## Dependencies

- T12 (Create the edps-process-navigator skill)
- T13 (Build scene data from every process)
