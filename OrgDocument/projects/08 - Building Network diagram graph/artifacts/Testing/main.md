# Testing

## Purpose
Test plans, test results, and verification evidence for the network diagram graph software.

## Contents
- [`integration-test-report.md`](integration-test-report.md) — EDPS skill-suite integration run last run after T12 added entity properties and highlighting (99/99 checks passed)
- [`integration-test-results.json`](integration-test-results.json) — The same results in machine-readable form
- [`validation-report.md`](validation-report.md) — T15 validation of the map against SC-001 to SC-008 and R-001 to R-021 (draft: two owner checks open)
- [`org-model-map-data.json`](org-model-map-data.json) — Map data built from the repository's orgModel by `org-model-map` (T07); valid against map data format 2.0
- [`org-model-map.html`](org-model-map.html) — The map page built from the real orgModel by `build_map_page.py` (T09 model tree, T10 relationship view, T11 focus and exploration, T12 entity properties and cross-boundary highlighting)
- [`org-model-map-sample.html`](org-model-map-sample.html) — The same page with the T08 sample data embedded, for trying every kind of line
- [`org-model-map-test.html`](org-model-map-test.html) — The page built from the uploaded eService Express sample models in [`Sample Data/test-orgModel/`](../Sample%20Data/test-orgModel/) (test only; 3 entities, no two-ended relationships, see DD-012)
