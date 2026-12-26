# T10 - Link each model folder to its pages

**Task ID**: T10  
**Phase**: Phase 4 - Integration  
**Priority**: P1-High  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.3–0.6 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-25

## Description

Each model folder's main.md links to its level's map and navigator. The skills that create model folders write the link; a one-time pass adds it to the existing folders; the orgModel's hierarchy index links to the organization-level pages.

## Objectives

- Pages are one click away from the model

## Detailed Requirements

Covers R-031, R-032, R-033 (goals SC-002).

- **FR-10.1**: Link line added to the main.md templates of the skills that create model folders (edps-project-document-management, edps-hierarchy-management, edps-documentation-automation)
- **FR-10.2**: edps-hierarchy-management writes the organization-level links into hierarchy-index.md
- **FR-10.3**: The 14 existing model folders get the link once

## Acceptance Criteria

- [x] Every model folder's main.md links to two pages that exist after the build (14 of 14 in this orgModel; the pages are built into the repository in T11)
- [x] A newly decomposed folder gets the link from the skill (the main.md stub of edps-hierarchy-management, the template of edps-documentation-automation, the process template of edps-project-document-management)
- [x] hierarchy-index.md links to the organization-level pages

## Result

- Rule: `edps-hierarchy-management/references/navigation.md` §7e defines the **Browse** line and its path (one `../` per part of the folder's number path, plus one); hierarchy-management 2.3.0 (stub and decomposition step), documentation-automation 1.4.0 (template; keeps the line when regenerating), project-document-management 2.4.0 (process template)
- `build_metadata.py` writes the organization-level line into the orgModel's `hierarchy-index.md`
- `edps-model-navigation/scripts/model_links.py` (skill 0.5.0): lists model folders without the line (exit 1 if any) and with `--add` adds it once, as its own paragraph after the heading's key-value lines; the build itself still never writes into the orgModel
- One-time pass on this orgModel: 14 `main.md` files and the index, 30 added lines, nothing else changed
- edps-migration-tools' conversion test skips links into `Model navigation/`, whose pages the build writes
- `test_model_links.py`: 6 tests; run_suite.py 123 of 123

## Dependencies

- T01 (Design the per-level pages and the Model navigation folder)
