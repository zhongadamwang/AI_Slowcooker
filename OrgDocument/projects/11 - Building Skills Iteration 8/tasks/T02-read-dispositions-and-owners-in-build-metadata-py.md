# T02 - Read Dispositions and Owners in build_metadata.py

**Task ID**: T02
**Phase**: Phase 1 - Metadata and Scripts
**Priority**: P0
**Estimated Effort**: 2.67 person-days (PERT 1.5/2.5/4.5, confidence 70%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: development
**Created**: 2026-12-14
**Last Updated**: 2026-12-14

## Description

Teach build_metadata.py to read %% Disposition: comments and the domain-model.md Owner column, write disposition, rationale and owner into the metadata, keep them across refreshes like domain_class, report STALE in --check when a disposition comment and the metadata disagree, and show per-model disposition counts and pending planned sub-models in hierarchy-index.md.

## Detailed Requirements

- **Requirements**: R-005, R-006, R-013, R-030, R-032, R-033, R-044 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-007, SC-008 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] A %% Disposition: comment is written to the node's disposition and rationale — *Done when: test_build_metadata.py fixture with each disposition value*
- [ ] Disposition, rationale and owner survive a refresh — *Done when: Refresh test, as for domain_class*
- [ ] --check reports STALE when the diagram comment and the metadata disagree — *Done when: Test with a mismatched fixture*
- [ ] hierarchy-index.md shows decomposed / planned / leaf / out-of-scope counts per model and lists planned controls — *Done when: Index test; --index on this branch's orgModel shows 11 decomposed and 46 with no disposition*

## Deliverables

- `.github/skills/hierarchy-management/scripts/build_metadata.py`
- `.github/skills/hierarchy-management/scripts/test_build_metadata.py`
- `.github/skills/hierarchy-management/references/build-refresh.md`

## Dependencies

- T01 - Extend the Metadata Schema to 1.4

## Risks

- Refreshing the real orgModel rewrites files unexpectedly — *Mitigation: Run --check first and compare the diff*
