# T06 - Extend migration-tools to Convert Older Trees

**Task ID**: T06
**Phase**: Phase 3 - Conversion
**Priority**: P0
**Estimated Effort**: 3.83 person-days (PERT 2/3/6, confidence 71%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: development
**Created**: 2026-12-11
**Last Updated**: 2026-12-11

## Description

Add a conversion mode to migration-tools that takes a document tree made with earlier skill versions and renames process and sub-model folders to index-only names, updates folder fields in the metadata, rewrites relative links that point into renamed folders, adds the number and name to each main.md, and writes the number-to-name index. Keep the preview mode that changes nothing, and report every rename and link change.

## Detailed Requirements

- **Requirements**: R-008, R-014, R-003, R-012 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-004, SC-002 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] Preview lists every rename and link change and changes no file — *Done when: Unit test comparing the tree before and after preview*
- [ ] Apply converts an old-named fixture with at least two sub-model levels into the same tree T03 builds for new projects — *Done when: Unit test*
- [ ] No information is lost: every model name and every link target before conversion can be found after it — *Done when: Unit test that checks names and resolves every link*
- [ ] Running apply twice changes nothing the second time — *Done when: Unit test*

## Deliverables

- Conversion mode in migration-tools, with tests and documentation

## Dependencies

- T03 - Update hierarchy-management for Index-Only Folders

## Risks

- Links written in unusual forms are not rewritten — *Mitigation: Resolve every link in the converted tree as part of the apply check and report unresolved ones*
