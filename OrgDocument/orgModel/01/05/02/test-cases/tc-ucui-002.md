<!-- Identifier: tc-ucui-002 -->
<!-- Last Updated: 2026-12-13 -->

# tc-ucui-002: The use-case model traces every use case to a requirement and its actors to the boundary

| Field | Value |
|---|---|
| Category | Functional |
| Process step | [2. Generate the use-case model](../process.md) |
| Skill | edps-usecase-generatemodel |
| Status | Planned |
| Origin | Written by PRJ-10 T06 |

## Before you start
A software or non-software boundary with domain model, process and collaboration.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Run `edps-usecase-generatemodel` on the boundary. | `use-case-model.md/.json` and one script per use case in `use-case-scripts/`; every use case cites a requirement; every actor is outside the boundary. |
