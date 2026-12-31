# T13 - Review the migrated rules with the owner

**Task ID**: T13  
**Phase**: Phase 5 - Verify and Release  
**Priority**: P1-High  
**Estimated Effort**: 0.71 person-days (PERT; calibrated 0.1–0.3 h)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-30  
**Last Updated**: 2026-12-30

## Description

The owner reads the migrated rules and asks an agent questions about a process's rules that it answers from the orgModel alone.

## Objectives

- The rules are useful without the source materials

## Detailed Requirements

Covers R-007, R-021 (goals SC-006).

- **FR-13.1**: Review rules.md files beside their domain models
- **FR-13.2**: An agent answers the owner's questions with only the orgModel in context
- **FR-13.3**: Feedback recorded; small fixes made, larger ones become tasks

## Acceptance Criteria

- [x] The owner confirms the rules read correctly and the answers needed no project file

## Dependencies

- T10 (Migrate the orgModel's rules)

## Outcome

A fresh agent answered five questions from the orgModel alone (17 orgModel files, no project file), all correct; the owner confirmed. BR-048 revised; `--render` fixed to name the Markdown after its JSON. See [rules-review.md](../artifacts/Testing/rules-review.md).
