# T09 - Write the Conversion Guide and Release Notes

**Task ID**: T09
**Phase**: Phase 4 - Validation & Release
**Priority**: P1
**Estimated Effort**: 1.0 person-days (PERT 0.5/1/1.5, confidence 92%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: documentation
**Created**: 2026-12-11
**Last Updated**: 2026-12-11

## Description

Document the new naming for skill users and how to convert a document tree made with earlier skill versions using migration-tools (preview, apply, checks), and write release notes listing the changed skills.

## Detailed Requirements

- **Requirements**: R-008, R-014 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-004 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] Following the guide on a copy of an old-named tree converts it without help — *Done when: Walkthrough on a fixture copy recorded*
- [ ] The release notes list every changed skill and what changed in each — *Done when: Matches the T01 inventory and T04 checklist*

## Deliverables

- artifacts/Documentation/conversion-guide.md
- Release notes

## Dependencies

- T06 - Extend migration-tools to Convert Older Trees
- T08 - End-to-End Validation

## Risks

- Users convert without preview and lose links — *Mitigation: Guide makes preview the first step and explains the report*
