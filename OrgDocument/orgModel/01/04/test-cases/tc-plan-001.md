<!-- Identifier: tc-plan-001 -->
<!-- Last Updated: 2026-12-13 -->

# tc-plan-001: Every in-scope requirement is covered by a task with testable acceptance criteria

| Field | Value |
|---|---|
| Category | Functional |
| Process step | [1. Derive the tasks](../process.md) |
| Skill | edps-plan-derivetasks |
| Status | Planned |
| Origin | Written by PRJ-10 T04 |

## Before you start
A project with requirements, goals and (if made) scope analysis.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Run `edps-plan-derivetasks`, then its gate. | `task-breakdown.json/.md` and one task file per task; every in-scope requirement maps to a task; the dependency graph has no cycles. |
