# T04 - Find the entities that need a lifecycle

**Task ID**: T04  
**Phase**: Phase 2 - The Lifecycle Skill  
**Priority**: P1-High  
**Estimated Effort**: 1.08 person-days (PERT; calibrated 0.3–0.6 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-25  
**Last Updated**: 2026-12-26

## Description

List the entities that need a lifecycle and keep the owner's decisions about them.

## Objectives

- One list the owner confirms once

## Detailed Requirements

Covers R-015, R-016 (goals SC-001, SC-003).

- **FR-04.1**: An entity needs a lifecycle when its class has a status or state property or a changing message goes to it; enumerations and reference data do not
- **FR-04.2**: The owner's decision (needs one, needs none) is recorded where the design puts it; an entity recorded as needing none is not flagged again
- **FR-04.3**: The check warns on an entity that needs a lifecycle and has none

## Acceptance Criteria

- [x] The list for a fixture orgModel matches the rule
- [x] A recorded 'none' silences the warning

## Work Done (2026-12-26)

- `check_lifecycles.py --needs` lists the entities that need a lifecycle, the reasons (a status or state property; each changing message with a non-creating verb), the home and the recorded decision; LC-8 warns, at the home, for each one without a decision. A `Without a lifecycle` row records "none".
- On this orgModel it lists the 11 entities the design predicted, all without a decision yet, in 0.03 s.

## Dependencies

- T02 (Read and check lifecycles)
