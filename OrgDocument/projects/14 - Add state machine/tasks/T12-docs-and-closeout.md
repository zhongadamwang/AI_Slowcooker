# T12 - Document the lifecycles and close the project

**Task ID**: T12  
**Phase**: Phase 5 - Verify and Release  
**Priority**: P0-Critical  
**Estimated Effort**: 1.12 person-days (PERT; calibrated 0.3–0.7 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-26

## Description

Update the SKILL.md files, INDEX.md and README.md, raise versions, write the change summary and get the owner's sign-off.

## Objectives

- Close with the docs matching the scripts

## Detailed Requirements

Covers R-003, R-020 (goals SC-001, SC-002, SC-003, SC-004, SC-005, SC-006).

- **FR-12.1**: SKILL.md quick starts run as written
- **FR-12.2**: Versions raised; INDEX and README updated
- **FR-12.3**: Change summary in artifacts/Documentation
- **FR-12.4**: Owner sign-off

## Acceptance Criteria

- [x] Every command in the SKILL.md files runs
- [x] run_suite.py and gate lint pass: 130/130, 46/46
- [x] The owner signs off: "I would like to sign off PRJ-14" (2026-12-26)

## Work Done (2026-12-26)

- **Commands run**: every command in the `edps-entity-lifecycle` SKILL.md, and the `place_classes.py` preview. Two failed as written and were fixed: the propose example named a class that is only an example (now `--class <Class>`), and `--undecided` with every entity decided stopped with a usage error (it now says there is nothing to draft and exits 0; one new test, 65 in all).
- **Docs**: the Propose section says where `--apply` puts a draft (before the Without a lifecycle table); the interim status line removed.
- **Versions**: `edps-entity-lifecycle` 0.4.0 → 1.0.0. The other skills were raised in T06 and T07: documentation-automation 1.5.0, orgmodel-update 1.6.0, hierarchy-management 2.4.0, workflow-orchestrator 2.3.0, INDEX 2.13.0.
- **Checks**: run_suite 130/130; gate lint 46/46; the S45 gate passes; `check_lifecycles.py`: 0 errors, 0 warnings, 0 undecided.
- **Change summary**: [change-summary.md](../artifacts/Documentation/change-summary.md).

## Dependencies

- T07 (Gate, catalogue and suite for the new skill)
- T10 (Tests across the skills)
- T11 (Review the lifecycles with the owner)
