<!-- Identifier: tc-ucui-004 -->
<!-- Last Updated: 2026-12-13 -->

# tc-ucui-004: Every UI model entry aggregates domain entities of its own boundary

| Field | Value |
|---|---|
| Category | Functional |
| Process step | [3. Generate the UI model](../process.md) |
| Skill | edps-ui-generatemodel |
| Status | Planned |
| Origin | Written by PRJ-10 T06 |

## Before you start
A software boundary with a UI model.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Inspect each UIModelEntry's domain_entity_refs. | Each reference resolves to a class in that boundary's domain-model.md. |
