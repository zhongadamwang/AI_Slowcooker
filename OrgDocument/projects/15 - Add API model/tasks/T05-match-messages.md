# T05 - Match operations to collaboration messages

**Task ID**: T05  
**Phase**: Phase 3 - Alignment Checks  
**Priority**: P0-Critical  
**Estimated Effort**: 1.67 person-days (PERT; calibrated 0.4–0.8 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-26  
**Last Updated**: 2026-12-26

## Description

Check both ways that each message from an outside actor into the boundary's entry participant has an operation, and each operation a message.

## Objectives

- The API model and the collaboration diagram stay in step

## Detailed Requirements

Covers R-008, R-017 (goals SC-003).

- **FR-05.1**: Read the boundary's collaboration.md: the entry participant and the messages outside actors send it
- **FR-05.2**: Match operations to messages by the designed rule
- **FR-05.3**: A message with no operation, or an operation with no message, fails the round

## Acceptance Criteria

- [x] Tests for a matched message, an unmatched message and an operation with no message: A8 (no operation, two operations), A9 (operation answering no message), case and spaces ignored, replies and inner messages left out
- [x] Messages from people to a UI boundary are not asked for operations: a boundary used by a direct Clerk and an automated client passes with the Clerk's message unmatched

## Work Done (2026-12-26)

- The entry participant is a `boundary` participant inside the box; diagram actors are linked to use-case actors by label or id against `actor_name`; matching is done in `_check_api_model` with the other API checks.

## Dependencies

- T04 (Check API model references in the alignment round)
