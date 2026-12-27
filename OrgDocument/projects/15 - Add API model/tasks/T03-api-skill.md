# T03 - Create the edps-api-generatemodel skill

**Task ID**: T03  
**Phase**: Phase 2 - The API Model Skill  
**Priority**: P0-Critical  
**Estimated Effort**: 1.67 person-days (PERT; calibrated 0.4–0.8 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-26  
**Last Updated**: 2026-12-26

## Description

Create the new skill that generates and revises a boundary's API model from its use-case, domain and collaboration models.

## Objectives

- API models produced from evidence, not by hand

## Detailed Requirements

Covers R-003, R-004, R-010, R-014, R-019 (goals SC-001, SC-004).

- **FR-03.1**: SKILL.md: inputs, outputs, the generation steps, revision rules keeping operation IDs stable
- **FR-03.2**: A script that checks an api-model.json's shape and writes api-model.md from it
- **FR-03.3**: Runs only for a software boundary used by other systems; says so and stops otherwise
- **FR-03.4**: Organization-generic: no names from this organization or project

## Acceptance Criteria

- [x] The script accepts the worked API model and rejects broken ones in tests: 16 tests (shape problems one by one, rendering, the command)
- [x] api-model.md is regenerated identically from the JSON: rendering twice gives the same file (test)
- [x] Description within the 1,024-character cap: 813 characters; run_suite 133/133

## Work Done (2026-12-26)

- New skill `edps-api-generatemodel` 0.1.0: SKILL.md (inputs, outputs, workflow steps 0–4 modelled on edps-ui-generatemodel, quality checks), `scripts/api_model.py` (`--check`, `--render`, naming actors and entities from the boundary's use-case and domain models), `scripts/test_api_model.py`, `gate.json` (S46: files exist, software boundary, model and operation fields, OP-### format, changelog).
- Starter catalogue entry so the suite knows the skill: orchestrator 2.4.0 (S46 row, S00–S46, version history), INDEX 2.14.0 and README rows. T09 completes the round order and the neighbouring skills' hand-on lines.
- The worked example section is added with the example in T07.

## Dependencies

- T02 (Add the API model to the alignment contract)
