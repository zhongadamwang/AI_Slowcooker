# T03 - Create the rules extraction skill

**Task ID**: T03  
**Phase**: Phase 2 - Rules Format and Skill  
**Priority**: P0-Critical  
**Estimated Effort**: 1.67 person-days (PERT; calibrated 0.3–0.8 h)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-30  
**Last Updated**: 2026-12-30

## Description

Create the new skill that extracts rules and constraints from a project's requirements and analysis, with source references, as a proposal for the owner.

## Objectives

- Rules produced from evidence, traced to their sources

## Detailed Requirements

Covers R-004, R-006, R-008, R-010, R-023 (goals SC-001, SC-002).

- **FR-03.1**: SKILL.md: inputs (sanitized requirements, requirements, goals, W5H, domain concepts), steps, choosing each rule's home, revision rules keeping IDs stable
- **FR-03.2**: A script that checks a rules.json's shape and writes rules.md from it
- **FR-03.3**: Output is a proposal in the project's Analysis folder, not an orgModel write
- **FR-03.4**: Organization-generic: no names from this organization or project

## Acceptance Criteria

- [ ] The script accepts the designed rules and rejects broken ones in tests
- [ ] rules.md is regenerated identically from the JSON
- [ ] Description within the 1,024-character cap

## Dependencies

- T02 (Add rules to the alignment contract)
