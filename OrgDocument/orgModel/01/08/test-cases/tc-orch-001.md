<!-- Identifier: tc-orch-001 -->
<!-- Last Updated: 2026-12-13 -->

# tc-orch-001: A workflow runs its skills in order and stops at a failed gate

| Field | Value |
|---|---|
| Category | Process |
| Process step | [2. Run the workflow](../process.md) |
| Skill | edps-workflow-orchestrator |
| Status | Planned |
| Origin | Written by PRJ-10 T05 |

## Before you start
A project and the standard archetype.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Run the workflow with one skill's output deliberately incomplete. | Skills run in the archetype's order; the incomplete one's gate fails and the workflow stops there, naming the gate. |
