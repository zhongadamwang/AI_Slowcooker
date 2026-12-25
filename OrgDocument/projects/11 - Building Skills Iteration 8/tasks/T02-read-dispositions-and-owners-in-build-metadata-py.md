# T02 - Read Dispositions and Owners in build_metadata.py

**Task ID**: T02
**Phase**: Phase 1 - Metadata and Scripts
**Priority**: P0
**Estimated Effort**: 2.67 person-days (PERT 1.5/2.5/4.5, confidence 70%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: development
**Created**: 2026-12-14
**Last Updated**: 2026-12-14  
**Started**: 2026-12-14  
**Completed**: 2026-12-14

## Description

Teach build_metadata.py to read %% Disposition: comments and the domain-model.md Owner column, write disposition, rationale and owner into the metadata, keep them across refreshes like domain_class, report STALE in --check when a disposition comment and the metadata disagree, and show per-model disposition counts and pending planned sub-models in hierarchy-index.md.

## Detailed Requirements

- **Requirements**: R-005, R-006, R-013, R-030, R-032, R-033, R-044 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-007, SC-008 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] A %% Disposition: comment is written to the node's disposition and rationale — *Done when: test_build_metadata.py fixture with each disposition value*
- [x] Disposition, rationale and owner survive a refresh — *Done when: Refresh test, as for domain_class*
- [x] --check reports STALE when the diagram comment and the metadata disagree — *Done when: Test with a mismatched fixture*
- [x] hierarchy-index.md shows decomposed / planned / leaf / out-of-scope counts per model and lists planned controls — *Done when: Index test; --index on this branch's orgModel shows 11 decomposed and 46 with no disposition*

## Outcome

- `build_metadata.py` reads `%% Disposition: Id → planned | leaf-by-decision | out-of-scope — rationale` comments (`->`, `-` and `--` also accepted) and sets the control's `disposition`, `disposition_rationale` and status. Comments with no rationale, an unknown value, or naming a non-control or an absent participant are reported and ignored; a comment on a decomposed control is reported as out of date.
- A disposition recorded only in the metadata is kept on refresh, with a warning giving the comment to add; `refresh(check=True)` and `--check` report the file STALE until the comment exists (DD-004).
- Each model's entities table with an `Owner` column becomes its `domain_classes` entry; owners that are not a control or entity of the same model are reported and recorded as not known. A `Carry-Down Exclusions` table in a sub-model's `domain-model.md` becomes `carry_down_exclusions` on the decomposed control (DD-005). The file is written at 1.4, with `disposition_counts`, only when such content exists.
- Each process `hierarchy-index.md` has a Decomposition Dispositions table per model with a total row, and a Pending Sub-Models list of planned controls with their rationale.
- `references/build-refresh.md` documents the new sources and rules.
- Tests: 17 new in `test_build_metadata.py` (dispositions, refresh, stale check, ownership, exclusions, index, and the orgModel baseline); hierarchy-management 72/72; org-model-map 35, hierarchy-validation 15, migration-tools 11, orchestrator 30; suite 102/102; lint 43/43; HX-6 pass; map built with 0 warnings.
- On this branch: `--index` rewrote only the three process `hierarchy-index.md` files (metadata unchanged, still 1.3). Totals: 57 controls, 11 decomposed, 46 not recorded (01: 54 with 11 decomposed; 03: 3; 02: no diagram).
- Not done here: the Level 0/1 decomposition-candidate rule (R-008, R-009) still uses the message threshold in `build_metadata.py`; T04 changes the instructions and should change this rule in the script too.

## Deliverables

- `.github/skills/edps-hierarchy-management/scripts/build_metadata.py`
- `.github/skills/edps-hierarchy-management/scripts/test_build_metadata.py`
- `.github/skills/edps-hierarchy-management/references/build-refresh.md`

## Dependencies

- T01 - Extend the Metadata Schema to 1.4

## Risks

- Refreshing the real orgModel rewrites files unexpectedly — *Mitigation: Run --check first and compare the diff*
