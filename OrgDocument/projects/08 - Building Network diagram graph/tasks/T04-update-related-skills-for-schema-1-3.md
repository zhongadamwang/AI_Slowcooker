# T04 - Update Related Skills for Schema 1.3

**Task ID**: T04  
**Phase**: Phase 1 - Decisions & Data Foundation  
**Priority**: P1  
**Estimated Effort**: 3.33 person-days (PERT 2/3/6, confidence 76%)  
**Status**: Not Started  
**Assigned**: Unassigned  
**Category**: integration  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-10

## Description

Bring the other skills that read or write hierarchy-metadata.json in line with schema 1.3: hierarchy-validation checks box_boundary against each collaboration.md; orgmodel-update and documentation-automation run the refresh operation after they change a collaboration diagram (G-03); change-impact-analysis and edps-compliance are confirmed to accept the new optional fields.

## Detailed Requirements

- **Requirements**: R-020 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-008 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] hierarchy-validation reports an error when a node's box_boundary does not match a box in its source_diagram, and passes when it does — *Done when: Fixture tests for both cases*
- [ ] After orgmodel-update or documentation-automation changes a collaboration.md, hierarchy-metadata.json reflects the change without a manual step — *Done when: Demonstrated on a fixture or documented step in each skill's workflow*
- [ ] change-impact-analysis and edps-compliance run without errors on a schema 1.3 file — *Done when: Their tests pass with a 1.3 fixture*
- [ ] integration-testing passes for the skill suite — *Done when: integration-test-report shows no failures*

## Deliverables

- Updated SKILL.md files and tests for the affected skills

## Dependencies

- T03 - Add Build/Refresh Operation to hierarchy-management

## Risks

- Changes ripple into gates and the orchestrator catalogue — *Mitigation: Run integration-testing after each skill change*
