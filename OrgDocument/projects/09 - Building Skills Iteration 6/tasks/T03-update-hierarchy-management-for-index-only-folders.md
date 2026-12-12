# T03 - Update hierarchy-management for Index-Only Folders

**Task ID**: T03
**Phase**: Phase 2 - Skills
**Priority**: P0
**Estimated Effort**: 3.5 person-days (PERT 2/3/6, confidence 71%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: development
**Created**: 2026-12-11
**Last Updated**: 2026-12-11

## Description

Make hierarchy-management create and recognise index-only folders: decomposition creates NN sub-model folders, build_metadata.py recognises exactly-two-digit folders, main.md files start with the model's number and name, and the number-to-name index is generated on build/refresh. Update its SKILL.md, references and tests.

## Detailed Requirements

- **Requirements**: R-007, R-011, R-012, R-015, R-010, R-018 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-003, SC-007 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] Decomposing a control participant creates a folder named with the next 2-digit index, whose main.md starts with the number and name — *Done when: Unit test on a fixture*
- [ ] build_metadata.py builds the same nodes from an index-only tree as from the equivalent old-named tree — *Done when: Unit test comparing both fixtures*
- [ ] Build/refresh writes the number-to-name index in the place and format T02 defines — *Done when: Unit test*
- [ ] SKILL.md, references and gate describe only the new naming — *Done when: No remaining NN-NameBoundary pattern except where older trees are described*
- [ ] Decomposition has no depth limit: a sub-model can be created at any level — *Done when: No depth check in hierarchy-management scripts or SKILL.md*

## Deliverables

- Updated hierarchy-management skill and tests

## Dependencies

- T02 - Specify the Index-Only Naming Convention

## Risks

- Old-named trees stop building before they are converted — *Mitigation: Have build_metadata.py report an old-named folder with a pointer to migration-tools instead of silently skipping it*
