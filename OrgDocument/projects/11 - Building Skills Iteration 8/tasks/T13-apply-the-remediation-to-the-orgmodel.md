# T13 - Apply the Remediation to the orgModel

**Task ID**: T13
**Phase**: Phase 5 - Model Remediation and Close
**Priority**: P0
**Estimated Effort**: 4.0 person-days (PERT 2.5/3.5/7.5, confidence 55%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: integration
**Created**: 2026-12-14
**Last Updated**: 2026-12-15  
**Started**: 2026-12-15  
**Completed**: 2026-12-15

## Description

Write the decisions into this branch's orgModel: %% Disposition: comments, Sub-Processes rows, Owner columns, carried-down classes or exclusions, domain_class mappings where names differ, and any agreed decompositions with documentation-automation. Refresh the metadata.

## Detailed Requirements

- **Requirements**: R-049, R-051, R-052 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-010 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] Every control has a disposition in the diagram and the metadata — *Done when: build_metadata.py --check reports nothing stale*
- [x] Every business class has an owner and every carry-down passes — *Done when: HE-2 and HE-3 report nothing*
- [x] Agreed decompositions have full child models — *Done when: S10 gate passes*

## Outcome

The T12 decisions ([disposition-decisions.md](../artifacts/Analysis/disposition-decisions.md)) are in the orgModel.

- Dispositions: the 46 `%% Disposition: … → leaf-by-decision` comments were written by `backfill.py --apply` from a confirmed plan, which then refreshed the metadata. The 11 `%% Not decomposed:` comments they replace were removed.
- Sub-Processes: the `main.md` of all 13 models with a diagram lists every control (hierarchy-management §5): a link row for each of the 11 decomposed controls, and the disposition and rationale for each of the other 46.
- Owners: an `Owner` column in the entities table of 01, its 11 children and 03 (87 classes), and `## Carry-Down Exclusions` for UIPrototype (01/05/03) and OrgModel (01/05/01). No entity needed a `domain_class` mapping: every name already matches.
- S10 (DD-009): in `hierarchy-management/gate.json` (1.3.0), `boundary_folders_created`, `boundary_files_complete` and `parent_links_updated` apply only when `hierarchy_statistics.decomposed_count` is not 0; HC-1 still applies. Two new tests in `test_run_gate.py` (39 pass); the skill's Completion Gate section explains it. Without metadata those checks are skipped, so the gate reports incomplete.
- Checks: metadata 01 and 03 at schema 1.4 (87 owned classes), 02 at 1.3, all valid; `build_metadata.py --check` nothing stale. HC-1, HC-2, HE-1, HE-2 and HE-3 pass in strict mode for 01, 02 and 03. S10 passes for 01, 02 and 03 (02 and 03 with the folder checks not applicable). Map data valid: 50 entities, all with an owner, 10 drawn under a sub-model, 0 placeholders. HX-6 and HN-5 pass; no broken link in the 42 changed files; lint 43/43; suite 104/104.

## Deliverables

- `OrgDocument/orgModel/01`
- `OrgDocument/orgModel/03`

## Dependencies

- T12 - Owner Decisions on Dispositions and Ownership

## Risks

- Hand edits drift from the metadata — *Mitigation: Use the confirmed backfill to write, then --check*
