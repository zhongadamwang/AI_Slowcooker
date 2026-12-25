<!-- Identifier: tc-proto-001 -->
<!-- Last Updated: 2026-12-13 -->

# tc-proto-001: The screen inventory lists every screen, each traced to a UI model entry

| Field | Value |
|---|---|
| Category | Functional |
| Process step | [1. Generate the screen inventory](../process.md) |
| Skill | edps-screen-generateinventory |
| Status | Planned |
| Origin | Written by PRJ-10 T06 |

## Before you start
A software boundary with a UI model and requirements.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Run `edps-screen-generateinventory`. | `screen-inventory.md/.json` in `artifacts/UI Prototype/`; every screen cites one UI model entry and its requirements, never a domain entity directly. |
