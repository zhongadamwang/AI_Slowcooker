# T03 - Add Build/Refresh Operation to hierarchy-management

**Task ID**: T03  
**Phase**: Phase 1 - Decisions & Data Foundation  
**Priority**: P0  
**Estimated Effort**: 5.17 person-days (PERT 3/4/8, confidence 71%)  
**Status**: Completed  
**Assigned**: Project owner  
**Category**: development  
**Created**: 2026-12-10  
**Last Updated**: 2026-12-10  
**Started**: 2026-12-10  
**Completed**: 2026-12-10  
**Actual Effort**: under 1 day (started and finished the same day)

## Description

Add an operation to hierarchy-management that builds hierarchy-metadata.json for an existing orgModel process folder, or refreshes an existing one, by reading its collaboration.md files and sub-folders. It must work for processes that have never been decomposed (G-02), record each participant's box_boundary, and be safe to rerun after any orgModel edit (G-03).

## Detailed Requirements

- **Requirements**: R-001, R-002, R-003, R-004, R-005, R-020 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-001, SC-002, SC-008 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] Given a process folder with no hierarchy-metadata.json, when the operation runs, then a schema 1.3 file is written listing the root and every participant with type, level, parent and box_boundary — *Done when: Verified on a fixture process folder*
- [x] Given a decomposed process, the generated tree matches the folder structure: every [NN]-[Name]Boundary folder appears as a decomposed node with the correct parent — *Done when: Verified on a fixture with at least two levels*
- [x] Running the operation twice with no orgModel change produces an identical file apart from timestamps — *Done when: Idempotence check passes*
- [x] Adding an entity participant to a collaboration.md and rerunning adds that node with the right box_boundary — *Done when: Verified on a fixture*
- [x] The hierarchy-management gate and unit tests pass — *Done when: run_gate.py and the skill's tests are green*

## Deliverables

- Updated hierarchy-management SKILL.md
- Build/refresh script and tests

## Dependencies

- T02 - Extend hierarchy-metadata.json Schema (v1.3)

## Risks

- Parsing Mermaid box blocks from Markdown is fragile — *Mitigation: Reuse diagram-generatecollaboration's box conventions and test against every existing collaboration.md*

## Outcome

- Operation: `--op refresh` in [hierarchy-management SKILL.md](../../../../.github/skills/edps-hierarchy-management/SKILL.md). Rules are in [build-refresh.md](../../../../.github/skills/edps-hierarchy-management/references/build-refresh.md); the script is `.github/skills/edps-hierarchy-management/scripts/build_metadata.py`.
- Tests: `test_build_metadata.py`, 10 tests. They cover an undecomposed process, a three-level fixture with folders linked by a `%% Decomposition:` comment and by folder name, byte-identical reruns, an added entity appearing with the right box, manual fields kept, statistics, an unmatched folder reported, and a valid in-memory build for every real orgModel process. The integration suite passes 94/94.
- Gate: the hierarchy-management gate PASSED on a decomposed fixture built by the script. No real orgModel process is decomposed yet, so the gate's boundary-folder checks cannot pass on real data.
- Dry run on the real orgModel, writing nothing yet (that is T05):
  - 01 - Skill Development Process: 39 participants in 8 boxes, valid. One warning: `Dev` is labelled both "Developer" and "Developer Team Member".
  - 02 and 03: templates only (placeholder participant skipped).
  - 01 - Skill Development Process 2: no collaboration.md.
- Decisions taken while building:
  - Several sequence diagrams in one collaboration.md form one model, and repeated aliases are merged (first declaration wins, with a warning).
  - A child diagram's re-declared participants (the parent control and shared actors) are skipped.
  - An alias that clashes with a node in another branch is keyed `Parent.Alias`.
  - A participant with no stereotype defaults to control, with a warning.
