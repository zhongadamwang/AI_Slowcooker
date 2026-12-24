<!-- Identifier: tc-orgupdate-001 -->
<!-- Last Updated: 2026-12-13 -->

# tc-orgupdate-001: Only accepted changes are applied, and every affected model document and its metadata are updated

| Field | Value |
|---|---|
| Category | Process |
| Process step | [6. Apply to the org model](../process.md) |
| Skill | edps-orgmodel-update |
| Status | Planned |
| Origin | Written by PRJ-10 T05 |

## Before you start
An accepted integration plan and one rejected item.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Run `edps-orgmodel-update`, then `build_metadata.py --index`. | The accepted changes appear in process, collaboration, domain model, vocabulary and test cases; the rejected item does not; the metadata reports no invalid models. |
