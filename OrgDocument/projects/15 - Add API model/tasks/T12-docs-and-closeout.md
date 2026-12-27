# T12 - Document the API model and close the project

**Task ID**: T12  
**Phase**: Phase 5 - Verify and Release  
**Priority**: P0-Critical  
**Estimated Effort**: 1.12 person-days (PERT; calibrated 0.3–0.6 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-26  
**Last Updated**: 2026-12-26

## Description

Update the SKILL.md files, INDEX.md and README.md, raise versions, write the change summary and get the owner's sign-off.

## Objectives

- Close with the docs matching the scripts

## Detailed Requirements

Covers R-010, R-011 (goals SC-001, SC-002, SC-003, SC-004, SC-005, SC-006).

- **FR-12.1**: SKILL.md quick starts run as written
- **FR-12.2**: Versions raised; INDEX and README updated
- **FR-12.3**: Change summary in artifacts/Documentation
- **FR-12.4**: Owner sign-off

## Acceptance Criteria

- [x] Every command in the SKILL.md files runs: all commands in edps-api-generatemodel and edps-model-validatealignment exit 0 (validation written to a scratch folder; `--render` on the example leaves it unchanged)
- [x] run_suite.py and gate lint pass: 134/134, 47/47
- [x] The owner signs off: "I would like to sign off the project" (2026-12-27)

## Work Done (2026-12-27)

- **Versions**: `edps-api-generatemodel` 0.2.0 → 1.0.0 and its gate 1.0.0. Raised earlier: edps-model-validatealignment 1.2.0 (contract 1.3.0), workflow-orchestrator 2.4.0, usecase-generatemodel and ui-generatemodel 0.2.1, INDEX 2.14.0.
- **Change summary**: [change-summary.md](../artifacts/Documentation/change-summary.md).

## Dependencies

- T09 (Gate, catalogue and integration)
- T10 (Tests across the skills)
- T11 (Review the worked API model with the owner)
