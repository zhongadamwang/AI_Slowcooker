<!-- Identifier: tc-maint-002 -->
<!-- Last Updated: 2026-12-13 -->

# tc-maint-002: The metadata refresh records every model under its heading name and reports no invalid models

| Field | Value |
|---|---|
| Category | Functional |
| Process step | [2. Refresh the metadata and index](../process.md) |
| Skill | edps-hierarchy-management |
| Status | Planned |
| Origin | Written by PRJ-10 T08 |

## Before you start
A model tree just updated, including a renamed model whose old metadata file was removed.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Run `python3 .github/skills/edps-hierarchy-management/scripts/build_metadata.py --index OrgDocument/orgModel`. | Each process's `hierarchy-metadata.json` and the index are written; the renamed model appears under its new heading name; no INVALID or OLD-NAMING report. |
