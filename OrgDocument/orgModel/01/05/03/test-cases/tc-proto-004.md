<!-- Identifier: tc-proto-004 -->
<!-- Last Updated: 2026-12-13 -->

# tc-proto-004: The interaction flow matches the mockup's real transitions

| Field | Value |
|---|---|
| Category | Functional |
| Process step | [4. Draw the interaction flows](../process.md) |
| Skill | edps-screen-generateflow |
| Status | Planned |
| Origin | Written by PRJ-10 T06 |

## Before you start
A complete mockup.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Run `edps-screen-generateflow` and follow each edge in the mockup. | `interaction-flows.md` has one edge for each observed navigation and dialog transition, and no edge the mockup lacks. |
