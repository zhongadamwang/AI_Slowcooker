# T06 - Existing skills keep lifecycles and run the check

**Task ID**: T06  
**Phase**: Phase 3 - Integration  
**Priority**: P1-High  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.3–0.6 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-26

## Description

edps-documentation-automation and edps-orgmodel-update keep the Lifecycles section when they write a domain model or collaboration diagram, and run the check afterwards.

## Objectives

- Lifecycles survive model updates

## Detailed Requirements

Covers R-019, R-021 (goals SC-004).

- **FR-06.1**: Both skills' instructions and templates keep an existing Lifecycles section
- **FR-06.2**: After writing, they run the check and report its warnings in their summaries
- **FR-06.3**: Any other skill that writes domain-model.md is found and updated the same way

## Acceptance Criteria

- [x] A test regenerates a fixture model with a Lifecycles section and keeps it: for `place_classes.py`, the only one of the three that is a script (two tests); the two instruction-only skills are guarded by `test_writing_skills.py`, which checks their wording
- [x] Both skills' summaries list the check's warnings (documentation-automation reports them with its other checks; orgmodel-update writes an `### Entity Lifecycles` section of its summary)

## Work Done (2026-12-26)

- **edps-documentation-automation 1.5.0**: the domain-model template carries an existing `## Lifecycles` section over unchanged, after Entities and Exposed from Sub-Domains; a Lifecycles rule; it runs `check_lifecycles.py` after writing and reports the findings; a checklist item.
- **edps-orgmodel-update 1.6.0**: keeps the section when updating a domain model; a step 7 runs the check after changing a domain model or collaboration diagram, fixes LC errors it caused, updates a transition when the accepted change says which state a new or renamed message leads to, and reports the rest under `### Entity Lifecycles` in its summary.
- **edps-hierarchy-management 2.4.0**: `place_classes.py` moves a class's lifecycle and its Without-a-lifecycle row to the class's home, adding the section where the format puts it and removing a section left empty; running it again changes nothing (two new tests, 17 in all).
- Found while testing: `place_classes.py` puts Exposed from Sub-Domains right after Entities on every run, so a new Lifecycles section goes after that table, or the two would swap on each run. `propose_lifecycle.py` and the format now say the same (one new test).
- No other skill writes an existing `domain-model.md`: `edps-project-document-management` and `edps-hierarchy-management`'s decomposition write new stubs, which have no lifecycles.

## Dependencies

- T02 (Read and check lifecycles)
