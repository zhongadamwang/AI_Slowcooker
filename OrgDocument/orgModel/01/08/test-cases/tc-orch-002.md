<!-- Identifier: tc-orch-002 -->
<!-- Last Updated: 2026-12-13 -->

# tc-orch-002: A workflow resumes in a later session from its project state

| Field | Value |
|---|---|
| Category | Process |
| Process step | [2. Run the workflow](../process.md) |
| Skill | edps-workflow-orchestrator |
| Status | Planned |
| Origin | Written by PRJ-10 T05 |

## Before you start
A `project-state.json` saved part-way through a workflow.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Resume the workflow with that state. | It continues from the next skill, without re-running completed ones. |
