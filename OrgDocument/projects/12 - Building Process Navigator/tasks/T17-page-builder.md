# T17 - Assemble the single-page navigator

**Task ID**: T17  
**Phase**: Phase 3 - The Page  
**Priority**: P0-Critical  
**Estimated Effort**: 1.67 person-days (PERT 1/1.5/3, confidence 84%)  
**Status**: Complete  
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

- [x] The built page opens from file:// and lists every process
- [x] The page makes no network request

## Dependencies

- T12 (Create the edps-process-navigator skill)
- T13 (Build scene data from every process)

## Completion Notes (2026-12-24)

**Actual effort**: about 45 minutes (estimate 1.67 person-days).

- `edps-process-navigator` 0.7.0: `scripts/build_navigator_page.py` (`--out`, default `OrgDocument/orgModel/process-navigator.html` beside the map; `--refresh` runs `build_metadata.py --index` first; `--data`; `--figures`), `assets/navigator-page.html` (template) and `assets/navigator-page.js` (page script: tokens from the figure set, process picker, scene path, Back to parent, light/dark switch, and an empty stage with caption and controls). The scene data is validated and the figure set checked before embedding; either failing writes nothing.
- `scripts/test_navigator_page.py`: 9 tests (embedding, no network reference, a caption containing `</script>`, which figure set is used, default output, refusals, the scene path).
- Built `OrgDocument/orgModel/process-navigator.html` with this organization's figure set; opened from `file://` in headless Chrome, it lists all 3 processes and shows the first scene's name and size. No `src`, `href`, `@import`, `url()` or `fetch` reaches outside the file.
- `run_suite.py`: 110 of 110.

