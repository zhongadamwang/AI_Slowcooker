# T03 - Add the Backfill Preview

**Task ID**: T03
**Phase**: Phase 1 - Metadata and Scripts
**Priority**: P0
**Estimated Effort**: 2.13 person-days (PERT 1.25/2/3.5, confidence 70%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: development
**Created**: 2026-12-14
**Last Updated**: 2026-12-15  
**Started**: 2026-12-15  
**Completed**: 2026-12-15

## Description

Add build_metadata.py --op backfill (or the migration-tools equivalent): a preview that proposes, for each control, decomposed where a sub-model folder exists and planned otherwise, and, for each entity participant, a domain_class matched by name or label. It writes nothing until the user confirms.

## Detailed Requirements

- **Requirements**: R-039, R-040, R-041 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-008 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] The preview lists a proposed disposition for every control and a proposed domain_class for every entity participant — *Done when: Run on this branch's 01 and 03: 11 decomposed, 46 planned, 73 entity matches*
- [x] Nothing is written without confirmation — *Done when: A test checks the files are unchanged after a preview*
- [x] Confirmed proposals are written as diagram comments and metadata — *Done when: A test applies a confirmed preview to a fixture*

## Outcome

- New `scripts/backfill.py` (a separate module beside `build_metadata.py`, which it reuses, rather than a `build_metadata.py` flag). Preview: `backfill.py PROCESS... [--plan PLAN.json]` prints proposals marked UNCONFIRMED and, with `--plan`, saves an editable JSON plan; nothing in the orgModel is written. Apply: `backfill.py --apply PLAN.json` writes only entries with `"confirmed": true` — a `%% Disposition:` comment after the control's declaration (replacing an existing one) and `domain_class` on entity nodes — then runs build/refresh. All confirmed entries are checked first; any invalid one means nothing is written.
- Controls: `decomposed` where a sub-model folder exists, otherwise `planned` (a default the owner changes in T12). Entities: matched by id, then label without spaces, then case-insensitively, against the model's entities table and class diagrams; entities re-declared from a model above are listed with a note, since their node lives in that model.
- hierarchy-management SKILL.md documents the Backfill Operation.
- On this branch, preview of 01 and 03: 57 controls — 11 decomposed, 46 planned; 73 entity participants, all matched by name (23 are re-declarations in child diagrams). The orgModel is unchanged after the preview.
- Tests: 9 in `test_backfill.py` (proposals, preview writes nothing, unconfirmed plan writes nothing, applying a confirmed plan to a fixture, invalid entry writes nothing, missing rationale, comment replacement, matching, orgModel baseline). hierarchy-management 81/81; org-model-map 35, hierarchy-validation 33, migration-tools 11, orchestrator 37; suite 104/104; lint 43/43.

## Deliverables

- `.github/skills/edps-hierarchy-management/scripts/build_metadata.py`
- `.github/skills/edps-hierarchy-management/scripts/test_build_metadata.py`

## Dependencies

- T02 - Read Dispositions and Owners in build_metadata.py

## Risks

- Proposed planned is taken as a decision — *Mitigation: The preview labels proposals as unconfirmed; T12 records the owner's choices*
