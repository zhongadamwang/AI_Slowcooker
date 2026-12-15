# T03 - Add the Backfill Preview

**Task ID**: T03
**Phase**: Phase 1 - Metadata and Scripts
**Priority**: P0
**Estimated Effort**: 2.13 person-days (PERT 1.25/2/3.5, confidence 70%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: development
**Created**: 2026-12-14
**Last Updated**: 2026-12-14

## Description

Add build_metadata.py --op backfill (or the migration-tools equivalent): a preview that proposes, for each control, decomposed where a sub-model folder exists and planned otherwise, and, for each entity participant, a domain_class matched by name or label. It writes nothing until the user confirms.

## Detailed Requirements

- **Requirements**: R-039, R-040, R-041 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-008 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] The preview lists a proposed disposition for every control and a proposed domain_class for every entity participant — *Done when: Run on this branch's 01 and 03: 11 decomposed, 46 planned, 73 entity matches*
- [ ] Nothing is written without confirmation — *Done when: A test checks the files are unchanged after a preview*
- [ ] Confirmed proposals are written as diagram comments and metadata — *Done when: A test applies a confirmed preview to a fixture*

## Deliverables

- `.github/skills/hierarchy-management/scripts/build_metadata.py`
- `.github/skills/hierarchy-management/scripts/test_build_metadata.py`

## Dependencies

- T02 - Read Dispositions and Owners in build_metadata.py

## Risks

- Proposed planned is taken as a decision — *Mitigation: The preview labels proposals as unconfirmed; T12 records the owner's choices*
