<!-- Identifier: tc-req-004 -->
<!-- Last Updated: 2026-12-13 -->

# tc-req-004: Goals, success criteria and KPIs cite requirements and invent no targets

| Field | Value |
|---|---|
| Category | Functional |
| Process step | [4. Extract the goals](../process.md) |
| Skill | edps-goals-extract |
| Status | Planned |
| Origin | Written by PRJ-10 T04 |

## Before you start
A project with `requirements.json`.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Run `edps-goals-extract`, then its gate. | Every item in `goals.json` cites a requirement id; a goal with no stated number has an open question instead of a made-up target. |
