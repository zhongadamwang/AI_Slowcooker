# T09 - Write the Conversion Guide and Release Notes

**Task ID**: T09
**Phase**: Phase 4 - Validation & Release
**Priority**: P1
**Estimated Effort**: 1.0 person-days (PERT 0.5/1/1.5, confidence 92%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: documentation
**Created**: 2026-12-11
**Last Updated**: 2026-12-11  
**Started**: 2026-12-11  
**Completed**: 2026-12-11

## Description

Document the new naming for skill users and how to convert a document tree made with earlier skill versions using migration-tools (preview, apply, checks), and write release notes listing the changed skills.

## Detailed Requirements

- **Requirements**: R-008, R-014 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-004 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] Following the guide on a copy of an old-named tree converts it without help — *Done when: Walkthrough on a fixture copy recorded*
- [x] The release notes list every changed skill and what changed in each — *Done when: Matches the T01 inventory and T04 checklist*

## Deliverables

- artifacts/Documentation/conversion-guide.md
- Release notes

## Dependencies

- T06 - Extend migration-tools to Convert Older Trees
- T08 - End-to-End Validation

## Risks

- Users convert without preview and lose links — *Mitigation: Guide makes preview the first step and explains the report*

## Outcome

- **[conversion-guide.md](../artifacts/Documentation/conversion-guide.md):**
  - what changed and why;
  - how to tell a tree needs converting;
  - before you start (new skills, commit first);
  - preview first, and how to read the report and each blocking problem;
  - apply, its checks and how to undo;
  - what to do afterwards, and other branches.
- **[release-notes.md](../artifacts/Documentation/release-notes.md):**
  - breaking changes;
  - every changed skill and what changed in it. The 17 skills plus the skills README match the T01 inventory, the T04 checklist and `git diff c1e0cf1 -- .github/skills`.
  - OrgDocument changes, validation and upgrading.
- **[Walkthrough](../artifacts/Testing/T09-guide-walkthrough.md):** the guide was followed on the repository as it was before PRJ-09, and converted both old-named trees without other help. It led to two clarifications in the guide and found a leftover old path in `screen-generateinventory/SKILL.md:154`, which is now fixed.
