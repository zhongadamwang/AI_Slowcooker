# T08 - End-to-End Validation

**Task ID**: T08
**Phase**: Phase 4 - Validation & Release
**Priority**: P0
**Estimated Effort**: 1.67 person-days (PERT 1/1.5/3, confidence 84%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: testing
**Created**: 2026-12-11
**Last Updated**: 2026-12-11  
**Started**: 2026-12-11  
**Completed**: 2026-12-11

## Description

Check every success criterion on the converted repository: naming, no information loss, all skills working (unit tests, integration suite, gates on existing projects), the 10-level path check, the reading aids, and PRJ-08's map pages rebuilt from the converted orgModel.

## Detailed Requirements

- **Requirements**: R-001, R-003, R-006, R-007, R-009, R-015, R-016 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-002, SC-003, SC-005, SC-007 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] SC-001 to SC-007 each have a recorded pass or fail with evidence — *Done when: validation-report.md in artifacts/Testing*
- [x] The integration suite passes and the gates of existing projects give the same results as before the change — *Done when: Before and after results recorded*
- [x] PRJ-08's map pages rebuilt from the converted orgModel show the same models, entities and lines as before — *Done when: Counts compared*

## Deliverables

- artifacts/Testing/validation-report.md

## Dependencies

- T05 - Add the Path-Length Check
- T07 - Convert OrgDocument to the New Naming

## Risks

- A failure late in the project forces rework in several skills — *Mitigation: Run the suite at the end of T03, T04 and T06, not only here*

## Outcome

All seven success criteria pass. The evidence is in [validation-report.md](../artifacts/Testing/validation-report.md).

- **Gates:** every gate was run on projects 01–08 from clean checkouts, before PRJ-09 (`c1e0cf1`) and after the conversion (`cc8cf6a`). All 344 results are identical.
- **Integration suite:** 99/99 before, 101/101 after.
- **Map data:** for both trees the before and after data differ only in paths and timestamps. orgModel has 4 models, 8 boundaries, 12 entities and 9 relationships; the PRJ-08 sample has 3, 3, 3 and 6.
- **Deep tree:** a tree with 10 sub-model levels under a 100-character clone folder has a longest path of 226 characters. HN-5 passes, and 8 more levels fit. The same tree with the old folder names would need 593 characters.
- **Not covered:** a real checkout on Windows.
