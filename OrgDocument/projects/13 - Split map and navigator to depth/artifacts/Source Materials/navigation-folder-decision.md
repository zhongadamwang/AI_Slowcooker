# Navigation Folder — Owner's Decision

**Project**: PRJ-13 Split map and navigator to depth
**From**: Project owner, in conversation
**Date**: 2026-12-25
**Status**: Original source; kept unchanged. It revises R-017 to R-019 and adds R-028 to R-030 in [requirements.md](../Analysis/requirements.md).

## 1. Decision (verbatim)

> Can we move them out of orgModel folder to a separate folder Model navigation? So they are not affecting the model data itself, but aligned with model hierarchy

Given after the answers to OQ-1 to OQ-8, about the per-level maps and navigators and their shared files.

## 2. How it was applied (2026-12-25)

- **Location**: `OrgDocument/Model navigation/`, beside `OrgDocument/orgModel/`. Its folders mirror the model folders (`01/`, `01/05/`, `01/05/01/`, …); each holds that level's map and navigator, and the organization level's pages and the shared files sit at its root.
- **What stays in the orgModel**: model data, plus the organization's figure set (`navigator-figure-set.js`) and verb settings (`navigator-settings.json`). These are inputs written for the organization, not generated, and PRJ-12's CHG-003 keeps them with the org model. Applied as a default; the owner can change it.
- **Links**: the current root pages (`OrgDocument/orgModel/org-model-map.html` and `process-navigator.html`) move, so links to them change. The live references (the two page skills and `edps-orgmodel-update`, orgModel 03's `main.md`, the organization domain model's page entry, and the map test cases in orgModel 03 and 01/05/01) are updated as part of the work. Records of closed projects are left as written.
