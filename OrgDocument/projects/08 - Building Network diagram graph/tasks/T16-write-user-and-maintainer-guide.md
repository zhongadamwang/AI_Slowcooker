# T16 - Write User and Maintainer Guide

**Task ID**: T16  
**Phase**: Phase 4 - Maintenance, Validation & Release  
**Priority**: P2  
**Estimated Effort**: 1.0 person-days (PERT 0.5/1/1.5, confidence 92%)  
**Status**: Completed  
**Assigned**: Unassigned  
**Category**: documentation  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-14  
**Completed**: 2026-12-14

## Description

Write a short guide for people exploring the map and for maintainers who update it after orgModel changes.

## Detailed Requirements

- **Requirements**: R-018, R-020 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-007, SC-008 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] The user section explains selecting models, entities and cross-boundary links in plain language — *Done when: Reviewed by the project owner*
- [x] The maintainer section lets someone who did not build the map run the update step successfully — *Done when: Followed once by someone else or in a fresh checkout*

## Progress

- 2026-12-13: [org-model-map-guide.md](../artifacts/Documentation/org-model-map-guide.md) written. **Using the map** covers opening the page, what each shape means, selecting models (tree, bubbles, rings, level tabs, Esc), entities and their cards, and lines across boundaries, in plain words. **Keeping the map up to date** covers the T14 update step, what each model file feeds into the map, the output messages, the other pages and the tests. Each statement was checked against the page code.
- 2026-12-13: Maintainer section followed in a fresh copy of the repository (every tracked file, with the day's changes): an entity "Skill Ledger" added to `01/collaboration.md`, the update step run as written; metadata and index refreshed, the entity on the page, and the missing-class warning as the guide's table describes (criterion 2).
- Open: the owner's review of the user section (criterion 1).

## Deliverables

- Guide in artifacts/Documentation

## Dependencies

- T14 - Make Map Updates Routine

## Result (2026-12-14)

The owner reviewed the guide's user section on 2026-12-14: "The guide's user section is fine". Recorded in the validation report.
