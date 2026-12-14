# Use-Case Script File Names

**Change ID**: SCOPE-CHG-001  
**Date Created**: 2026-12-12  
**Requested By**: Project owner  
**Type**: Scope addition after completion  
**Decision**: [DD-011](../Analysis/design-decisions.md)  
**Status**: Implemented (2026-12-12)

## Request

Name use-case script files `UC-[use case id].md`, where the use case id is a sequence number within one model, from 1 to 999.

## Reason

The owner's new PRJ-08 sample tree (commit 4572c7b) failed `hierarchy-validation` HN-5: six use-case script paths were 262–266 characters against the 259 limit. The folders were already index-only; the excess came from the script slugs (`UC-002-confirm-and-lock-package-revision.md`).

## Rule

- File name: `use-case-scripts/UC-[###].md`, for example `UC-001.md`. Three digits, `001` to `999`, unique within one use-case model (the existing per-boundary `use_case_id`).
- `script_ref` in `use-case-model.json` is always `use-case-scripts/[use_case_id].md`.
- The use case's name stays in the script heading and in `use-case-scripts/main.md`.
- A model that would need more than 999 use cases is decomposed instead.

## Impact Analysis

### Changed

| Where | Change |
|---|---|
| `usecase-generatemodel` | SKILL.md rule and templates; gate pattern `^use-case-scripts/UC-\d{3}\.md$`; worked example scripts renamed |
| `model-validatealignment` | Contract §3.2, §3.3 and folder layout; the validator reports a `script_ref` not named by its use case ID; fixture scripts renamed; new test |
| `hierarchy-management` | `references/folder-naming.md` names the rule |
| `hierarchy-validation` | HN-5 remediation text; test file names no longer use the old form |
| `migration-tools` | `convert_naming.py` renames old scripts and updates links, `script_ref` and in-tree mentions; a number used twice in one folder stops the run; 2 new tests; SKILL.md and reference |
| Skills README | Rows and the orgModel paragraph |
| PRJ-08 sample tree | Converted: 14 scripts renamed |
| PRJ-09 records | DD-011, naming convention §7, release notes, conversion guide, validation report addendum, plan changelog, metadata 1.3.0 |

### Not Changed

- Records of finished work (DD-007): no project records outside the PRJ-08 sample tree link to a script, so none changed.
- The PRJ-08 map page `org-model-map-test.html` does not show scripts and was not rebuilt.

Verification: [validation report addendum](../Testing/validation-report.md#addendum-2026-12-12-use-case-script-names-scope-chg-001).
