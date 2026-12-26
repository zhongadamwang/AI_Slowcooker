# T03 - Compare lifecycles with the messages

**Task ID**: T03  
**Phase**: Phase 2 - The Lifecycle Skill  
**Priority**: P0-Critical  
**Estimated Effort**: 1.67 person-days (PERT; calibrated 0.5–1.0 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-26

## Description

Warn where the lifecycles and the collaboration diagrams disagree, in both directions.

## Objectives

- Lifecycles and messages stay in step

## Detailed Requirements

Covers R-008, R-010, R-011, R-012, R-013, R-014 (goals SC-002).

- **FR-03.1**: Find each message to an entity in every collaboration diagram, with its verb, and the entity's class home through the hierarchy metadata
- **FR-03.2**: Changing verbs: the Process Navigator's deliverable verbs and the organization's override
- **FR-03.3**: Warn on a changing message with no matching transition, and on a transition naming a message no diagram contains; both warnings, never errors

## Acceptance Criteria

- [x] Fixtures cover a matched message, an unmatched one, a missing message and an entity used at another level
- [x] Read messages never warn

## Work Done (2026-12-26)

- `check_lifecycles.py` (skill 0.2.0) reads every `domain-model.md` and `collaboration.md` under the orgModel. A participant's class is its metadata node's `domain_class`, else its id; a class's home is the file that defines it, so a lifecycle covers messages from every level.
- LC-5 and LC-6 as designed, matching ignoring case and repeated spaces; parenthesised causes are never checked. Deliverable verbs come from `edps-process-navigator`'s own loader, so the organization's `navigator-settings.json` applies.
- `--report FILE` writes a JSON report with counts per code, for the gate in T07.
- Tests in `test_check_lifecycles.py` (20, shared with T04) on a small orgModel built by the test: matched, unmatched, missing and other-level messages, case and spacing, a settings verb, a metadata `domain_class`.
- Finding: only verbs on the deliverable list count as changes. "Close", for example, is not on it; an organization that uses such verbs adds them in `navigator-settings.json`. This orgModel's changing messages all use listed verbs.

## Dependencies

- T02 (Read and check lifecycles)
