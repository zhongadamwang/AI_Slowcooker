# T16 - Figure sets: core, contract, default and this organization's set

**Task ID**: T16  
**Phase**: Phase 2 - Look and Feel  
**Priority**: P0-Critical  
**Estimated Effort**: 2.92 person-days (PERT 1.5/2.5/6, confidence 52%)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-24  
**Last Updated**: 2026-12-24

## Description

Make figures and item icons something each organization gets for itself (CHG-003): a figure core every organization shares, a contract and checker for a figure set, a neutral default set, a figure sheet for review, and the steps for designing a set from an organization's context and model. Then design this organization's set, kept with its org model. Built into the page; no external files.

## Objectives

- Any organization can get its own consistent set of figures and item icons, checked against one contract
- This organization has its set, accepted by the owner

## Detailed Requirements

Covers R-004, R-005, R-006, R-007, R-015, R-021 as revised by CHG-003 (goals SC-003).

- **FR-16.1**: A figure set holds five figures, one per stereotype and role, item icons and an icon for each entity; its contract is documented and checked by a script
- **FR-16.2**: Input, deliverable and carried items are told apart by shape, not only colour (shared core)
- **FR-16.3**: Readable at the smallest size the stage uses; works in light and dark (tokens, overridable per set)
- **FR-16.4**: A neutral default set ships with the skill; an organization's own set lives in `OrgDocument/orgModel/navigator-figure-set.js`
- **FR-16.5**: A figure sheet shows a set and the model's entities for the owner to review
- **FR-16.6**: Drawn by the skill's user, so no licence terms apply

## Acceptance Criteria

- [x] Every stereotype and role in the scene data has a figure
- [x] `check_figures.py` passes for the default set and, with `--orgmodel --strict`, for this organization's set
- [x] The owner accepts this organization's set on the approved mock

## Dependencies

- T15 (Design the scene with the owner)

## Completion Notes (2026-12-24)

**Actual effort**: about 2.5 hours (estimate 2.92 person-days), including the rework for CHG-003.

- First drawn as one fixed set inside the skill; the owner then asked for figures generated for each organization from its context and model ([CHG-003](../artifacts/Changes/CHG-003-figure-sets-per-organization.md)).
- Skill `edps-process-navigator` 0.3.0: `assets/figure-core.js` (shared helpers, tokens, item badges that differ by shape, marks, `load(set)`), `assets/default-figure-set.js` (neutral default), `references/figure-set.md` (contract and design steps), `scripts/check_figures.py`, `scripts/build_figure_sheet.py` with `assets/figure-sheet.html`, and `scripts/test_figures.py` (15 tests).
- This organization's set: `OrgDocument/orgModel/navigator-figure-set.js`, "AI-assisted skill development", with an icon for all 45 entities; `check_figures.py --orgmodel --strict` passes.
- The owner accepted the set on the 01/03 mock on 2026-12-24. Milestone M2 (design approved) is reached.

