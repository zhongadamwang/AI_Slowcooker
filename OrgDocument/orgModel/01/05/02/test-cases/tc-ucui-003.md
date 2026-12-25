<!-- Identifier: tc-ucui-003 -->
<!-- Last Updated: 2026-12-13 -->

# tc-ucui-003: A UI model is made only for a software boundary

| Field | Value |
|---|---|
| Category | Functional |
| Process step | [3. Generate the UI model](../process.md) |
| Skill | edps-ui-generatemodel |
| Status | Planned |
| Origin | Written by PRJ-10 T06 |

## Before you start
One software and one non-software boundary, each with a use-case model.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Run `edps-ui-generatemodel` on both. | The software boundary gets `ui-model.md/.json`; the non-software boundary gets an empty model with `entries: []` and a `generation_note` explaining its boundary type. |
