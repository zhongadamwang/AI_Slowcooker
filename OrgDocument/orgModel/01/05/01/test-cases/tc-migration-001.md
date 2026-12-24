<!-- Identifier: tc-migration-001 -->
<!-- Last Updated: 2026-12-13 -->

# tc-migration-001: A tree with old folder names is converted to number-only names and every link still resolves

| Field | Value |
|---|---|
| Category | Process |
| Process step | [5. Convert a tree made with earlier skill versions](../process.md) |
| Skill | edps-migration-tools |
| Status | Planned |
| Origin | Written by PRJ-10 T06 |

## Before you start
A copy of a model tree with `[NN] - [Name]` and `[NN]-[Name]Boundary` folders.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Run `edps-migration-tools` in preview, then with `--apply --report conversion-report.md`. | The preview lists every rename; after applying, folders are named by number only, the report lists every rewritten link, and a link check finds no broken links. |
