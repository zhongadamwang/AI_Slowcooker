# T24 - Test the navigator and complete its gate

**Task ID**: T24  
**Phase**: Phase 4 - Verify and Release  
**Priority**: P0-Critical  
**Estimated Effort**: 2.25 person-days (PERT 1.5/2/4, confidence 84%)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-24  
**Last Updated**: 2026-12-24

## Description

Bring the tests together: data, roles and items, page behaviour, and the gate, so the navigator is checked like the other skills and its tests run without this repository's orgModel.

## Objectives

- The navigator is verified by the suite

## Detailed Requirements

Covers R-016, R-018, R-019, R-020 (goals SC-001, SC-002, SC-004).

- **FR-24.1**: Fixture-based tests; repository tests skip when the orgModel is absent
- **FR-24.2**: Page tests skip when no headless browser is installed
- **FR-24.3**: Gate checks the built page and the data

## Acceptance Criteria

- [x] `run_suite.py` passes, including the navigator's tests
- [x] The navigator's tests pass with OrgDocument/orgModel moved away

## Dependencies

- T19 (Step through a scene)
- T20 (Animate a scene)
- T21 (Move between levels and processes)
- T22 (Open a model's flow, domain model and sub-processes)
- T23 (Link the navigator and the org model map both ways)

## Completion Notes (2026-12-24)

**Actual effort**: about 45 minutes (estimate 2.25 person-days).

- **Gate** (`gate.json` 1.0.0): the orgModel index; a `scene-data.json` in the project's artifacts, in format 1.3, with every top-level section and processes, scenes and sources not empty; a `process-navigator.html` that embeds its scene data, figure set and scripts and has no `<script src>` or `<link>`. `run_gate.py --lint`: 44 of 44 clean. Run on this project: **PASSED**, 6 of 6 checks, quality 1.0.
- **Browser tests** (`test_navigator_browser.py`, 6 tests): the built page in headless Chrome, from a test orgModel: the picker and first steps, a choice card changing the path, step inside and back to the step left, Play to the last step at 2×, items travelling unless motion is reduced, opening from `#scene=` and the Flow tab's link. They skip when no browser is found (checked with `NAVIGATOR_BROWSER` pointing nowhere: 6 skipped). FR-24.2 asked for page tests to skip without a headless browser; the other page tests need only Node.js.
- **Independent of this orgModel**: all seven test files pass from a copy holding only `edps-process-navigator` and `edps-hierarchy-management`, with no orgModel anywhere.
- The project's copy of the page: [artifacts/Testing/process-navigator.html](../artifacts/Testing/process-navigator.html), beside [scene-data.json](../artifacts/Testing/scene-data.json); it has no map link, since the map is not in that folder.
- SKILL.md 0.14.0: the gate's checks and a Tests section. The navigator's tests: 97 in seven files. `run_suite.py`: 114 of 114.

