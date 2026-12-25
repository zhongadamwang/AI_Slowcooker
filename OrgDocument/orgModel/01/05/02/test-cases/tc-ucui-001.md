<!-- Identifier: tc-ucui-001 -->
<!-- Last Updated: 2026-12-13 -->

# tc-ucui-001: A boundary marked unknown is refused until its type is declared

| Field | Value |
|---|---|
| Category | Functional |
| Process step | [1. Check the boundary type](../process.md) |
| Skill | edps-usecase-generatemodel |
| Status | Planned |
| Origin | Written by PRJ-10 T06 |

## Before you start
A boundary folder whose main.md shows Boundary Type `unknown`.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Ask for its use-case model. | The skill stops and asks for the boundary type; nothing is written. |
