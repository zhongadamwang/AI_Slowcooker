# T05 - Propose draft lifecycles

**Task ID**: T05  
**Phase**: Phase 2 - The Lifecycle Skill  
**Priority**: P1-High  
**Estimated Effort**: 1.67 person-days (PERT; calibrated 0.5–1.0 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-26

## Description

Draft a lifecycle for an entity from the model, to preview and then add to its class home's domain-model.md.

## Objectives

- Start each lifecycle from the model, not a blank page

## Detailed Requirements

Covers R-017, R-021 (goals SC-003).

- **FR-05.1**: Draft states and transitions from the entity's status values and the messages that change it, in the order the diagrams give them
- **FR-05.2**: Preview by default; --apply adds the block to the Lifecycles section and changes nothing else in the file
- **FR-05.3**: A draft passes the structural and message checks

## Acceptance Criteria

- [x] A draft for a fixture entity passes the checks
- [x] Applying twice changes nothing
- [x] The rest of the domain-model.md is byte for byte unchanged

## Work Done (2026-12-26)

- `propose_lifecycle.py` (skill 0.3.0): `--class NAME` (repeatable) or `--undecided`; previews by default, `--apply` adds each draft to its class's home Lifecycles section, creating the section after Entities when missing, and leaves a class with a decision alone.
- Drafts follow the messages in diagram order: first creating message into `Created` (or `(created elsewhere)`), one state per other changing verb (`Mark implemented` → `Implemented`), later creating messages on the "changes without a state change" line. A `%% Proposed from the model` line marks them for review.
- 13 tests in `test_propose_lifecycle.py`: drafts, other-level messages, applied drafts pass the checks, only lines are inserted, section placement, applying twice, preview writes nothing.
- On this orgModel the drafts are starting points, not answers: ChangeRecord gets Created → Implemented (no Accepted or Rejected, since no message records the decision); TaskFile gets Created → Recorded → Updated (task status values are not in the model); ProcessNode, with a status property and no changing message, gets only Created. T09 refines them with the owner.
- run_suite 128/128.

## Dependencies

- T03 (Compare lifecycles with the messages)
- T04 (Find the entities that need a lifecycle)
