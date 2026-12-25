# T04 - Update Related Skills for Schema 1.3

**Task ID**: T04  
**Phase**: Phase 1 - Decisions & Data Foundation  
**Priority**: P1  
**Estimated Effort**: 3.33 person-days (PERT 2/3/6, confidence 76%)  
**Status**: Completed  
**Assigned**: Project owner  
**Category**: integration  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-10  
**Started**: 2026-12-10  
**Completed**: 2026-12-10  
**Actual Effort**: under 1 day (started and finished the same day)

## Description

Bring the other skills that read or write hierarchy-metadata.json in line with schema 1.3: hierarchy-validation checks box_boundary against each collaboration.md; orgmodel-update and documentation-automation run the refresh operation after they change a collaboration diagram (G-03); change-impact-analysis and edps-compliance are confirmed to accept the new optional fields.

## Detailed Requirements

- **Requirements**: R-020 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-008 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] hierarchy-validation reports an error when a node's box_boundary does not match a box in its source_diagram, and passes when it does — *Done when: Fixture tests for both cases*
- [x] After orgmodel-update or documentation-automation changes a collaboration.md, hierarchy-metadata.json reflects the change without a manual step — *Done when: Demonstrated on a fixture or documented step in each skill's workflow*
- [x] change-impact-analysis and edps-compliance run without errors on a schema 1.3 file — *Done when: Their tests pass with a 1.3 fixture*
- [x] integration-testing passes for the skill suite — *Done when: integration-test-report shows no failures*

## Deliverables

- Updated SKILL.md files and tests for the affected skills

## Dependencies

- T03 - Add Build/Refresh Operation to hierarchy-management

## Risks

- Changes ripple into gates and the orchestrator catalogue — *Mitigation: Run integration-testing after each skill change*

## Outcome

- **hierarchy-validation**: new rule HX-6 Box Boundary Consistency (ERROR) in SKILL.md, implemented by `.github/skills/edps-hierarchy-validation/scripts/check_box_boundaries.py`. It reuses the build/refresh parser. Its 6 tests cover the pass case, a wrong box, a null box for a boxed participant, a diagram edited without refresh, a 1.2 file, and the real orgModel. The rule count is now 15 (README, process 01 main.md).
- **orgmodel-update**: the EDPS-Hierarchy Guard previously triggered on the mere presence of `hierarchy-metadata.json`. After T05 that would have blocked direct updates to every process. It now triggers only for a boundary folder, or when a decomposition is recorded. The guard also gains step 5, which refreshes the metadata and orgModel index after writing a collaboration.md.
- **documentation-automation**: Step 1 now reads `root_process` and the node for its folder (the old text named fields the schema does not have). The new Step 7 refreshes the metadata after writing a collaboration.md.
- **edps-compliance**: HR-6 Metadata Currency now uses `build_metadata.py --check`, a content comparison, instead of file timestamps, which a fresh clone resets. It accepts 1.2 and 1.3.
- **change-impact-analysis**: it reads only the map fields and ignores 1.3 additions; a stale file is walked around or refreshed.
- **Criterion 3 note**: change-impact-analysis and edps-compliance have no executable tests of their own (they are instruction-only skills). Their file reads were reviewed against schema 1.3. Their one executable dependency, HR-6 through `build_metadata.py --check`, is covered by the build/refresh tests on 1.3 fixtures.
- **Integration**: [integration-test-report.md](../artifacts/Testing/integration-test-report.md), 95/95 passed.
