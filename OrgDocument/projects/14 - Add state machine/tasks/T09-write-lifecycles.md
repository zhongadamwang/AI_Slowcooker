# T09 - Write and check this organization's lifecycles

**Task ID**: T09  
**Phase**: Phase 4 - This Organization's Lifecycles  
**Priority**: P0-Critical  
**Estimated Effort**: 2.17 person-days (PERT; calibrated 0.7–1.3 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-26

## Description

Propose, review and apply a lifecycle for each confirmed entity, at its class home, and bring the check to no unexplained warnings.

## Objectives

- This organization's entities have their lifecycles

## Detailed Requirements

Covers R-002, R-004, R-008, R-009, R-011, R-012 (goals SC-001, SC-002).

- **FR-09.1**: Apply proposed lifecycles in their class homes, then refine them
- **FR-09.2**: Fix or explain every message warning
- **FR-09.3**: Refresh what reads the domain models (hierarchy metadata, Model navigation) and confirm nothing else changes

## Acceptance Criteria

- [x] Every confirmed entity has a lifecycle that renders on GitHub: all six render in Mermaid 10.9.1
- [x] The check reports no errors and no unexplained warnings: 6 lifecycles, 0 errors, 0 warnings, 0 entities without a decision
- [x] Existing suites and gates still pass: suite 130/130, gate lint 46/46

## Work Done (2026-12-26)

- States taken from the status values the skills write, not the mechanical drafts, and refined with the owner:
  - **ChangeRecord** (01/06): Proposed → Approved or Rejected → Implemented → Verified. The owner added a "Record the decision" message to 01/06's collaboration diagram (and step 2 of its process), so the decision is now checked against the diagrams; Verified, from edps-change-management, has no message yet.
  - **TaskFile** (01/01): Not Started → In Progress ⇄ Blocked → Completed; issue sync can complete or reopen a task directly; "Record the issue number" changes no state.
  - **GitHubIssue** (01/01): Open ⇄ Closed.
  - **ProjectRecord** (organization): Initialized → Planned → Development → Complete, confirmed by the owner.
  - **ProcessNode** (01/05/01): Available → Decomposed or Leaf; a Leaf can still be decomposed (owner).
  - **ModelFolder** (01/05): Stubbed → Documented; renames and use-case models change no state.
- `propose_lifecycle.py`'s `insert()` now adds a lifecycle before the Without a lifecycle table, with single blank lines (one new test).
- Refreshed what reads the models: 01's hierarchy metadata (four new messages), Model navigation (01/01, 01/05, 01/05/01, 01/06). Hierarchy validation reports the same findings as before.

## Dependencies

- T05 (Propose draft lifecycles)
- T06 (Existing skills keep lifecycles and run the check)
- T08 (Confirm which of this organization's entities need a lifecycle)
