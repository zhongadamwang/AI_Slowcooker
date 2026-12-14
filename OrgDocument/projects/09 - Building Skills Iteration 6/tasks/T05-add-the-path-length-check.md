# T05 - Add the Path-Length Check

**Task ID**: T05
**Phase**: Phase 2 - Skills
**Priority**: P1
**Estimated Effort**: 1.0 person-days (PERT 0.5/1/1.5, confidence 92%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: development
**Created**: 2026-12-11
**Last Updated**: 2026-12-11  
**Started**: 2026-12-11  
**Completed**: 2026-12-11

## Description

Add a check (in hierarchy-validation) that reports any model path that would exceed the Windows limit with a clone path of up to 100 characters, and a test that a tree 10 sub-model levels deep passes it.

## Detailed Requirements

- **Requirements**: R-001, R-016, R-018 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-005 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] A 10-level index-only fixture passes the check with a 100-character clone path assumed — *Done when: Unit test*
- [x] The check never fails or warns about a tree because of its depth alone; a tree deeper than 10 levels whose paths fit passes — *Done when: Unit test with a 12-level fixture*
- [x] A path that would exceed 260 characters is reported with its length and the folder to shorten — *Done when: Unit test with an over-long fixture*

## Deliverables

- Path-length rule and tests in hierarchy-validation

## Dependencies

- T02 - Specify the Index-Only Naming Convention

## Risks

- Long file names (not folders) push a path over the limit — *Mitigation: Measure against the longest file name the skills write, not just folder depth*

## Outcome

`hierarchy-validation` has a new rule, **HN-5 Path Length** (HN-4 was already taken), run by `scripts/check_path_length.py`:

- For every file in a model tree it computes `100 + 1 + path length from the repository root` (clone length, limit and file rule are options). Each path over 259 characters is an ERROR with its length and what to shorten:
  - for a tree with old folder names, conversion with `migration-tools`, with the length after conversion;
  - for a file whose path inside its model folder is over 80 characters, that file;
  - otherwise, the folders above the tree.
- A path inside its model folder over 80 characters is a WARNING, from the naming convention's file rule.
- Per tree it reports, as information, the longest path and how many more sub-model levels fit. There is no depth limit (R-018): depth alone is never reported.
- 9 unit tests cover:
  - a 10-level index-only tree with an 80-character file, which passes at 235 characters with 8 more levels left;
  - a 12-level tree, which passes with no depth message;
  - an over-long tree;
  - a long file;
  - the file-rule warning;
  - the options;
  - old names;
  - the real orgModel.
- SKILL.md documents the rule, its report row and its remediation. `hierarchy-management`'s folder-naming reference points to it.
- All skill tests pass, the suite passes 100/100, and 43/43 gates lint clean.

**Results on today's trees:**
- `OrgDocument/orgModel`: PASS. The longest path is 189 characters, with 4 more levels left under the old names.
- PRJ-08's `test-orgModel`: **FAIL**, with 5 files of 260–284 characters, because of the old folder names. After conversion the longest is 231 characters. This is the issue from the source material, now measured, and T07 must clear it.
