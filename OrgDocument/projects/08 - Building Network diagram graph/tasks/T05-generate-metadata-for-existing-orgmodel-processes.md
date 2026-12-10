# T05 - Generate Metadata for Existing orgModel Processes

**Task ID**: T05  
**Phase**: Phase 1 - Decisions & Data Foundation  
**Priority**: P0  
**Estimated Effort**: 2.48 person-days (PERT 1.5/2/4, confidence 71%)  
**Status**: Not Started  
**Assigned**: Unassigned  
**Category**: integration  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-10

## Description

Run the build operation on every orgModel process (01 Skill Development, 02 UI Prototype, 03 Network Diagram Graph) and create the orgModel-level index of process metadata files (G-05). Report business entities with no matching domain-model class (DD-003) and fix or record each mismatch.

## Detailed Requirements

- **Requirements**: R-001, R-002, R-005, R-013, R-020 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-002, SC-003 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] Every orgModel process folder with a collaboration.md has a schema 1.3 hierarchy-metadata.json — *Done when: Files present and valid against the schema*
- [ ] An orgModel index lists each process and the path to its hierarchy-metadata.json — *Done when: Index file present; every listed path exists*
- [ ] Every entity-type participant either matches a domain-model class by name or appears in a recorded mismatch list with a decision — *Done when: Mismatch report saved in artifacts/Analysis*

## Deliverables

- hierarchy-metadata.json per orgModel process
- orgModel index
- Entity/class mismatch report

## Dependencies

- T03 - Add Build/Refresh Operation to hierarchy-management

## Risks

- Empty or placeholder processes (for example 03, and the empty '01 - Skill Development Process 2' folder) give an empty tree — *Mitigation: Decide whether to include, skip or remove them and record it*
