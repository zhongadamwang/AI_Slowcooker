<!-- Identifier: tc-ucui-005 -->
<!-- Last Updated: 2026-12-13 -->

# tc-ucui-005: The alignment check passes when the domain, use-case and UI models agree, and names each mismatch when they do not

| Field | Value |
|---|---|
| Category | Functional |
| Process step | [4. Validate alignment](../process.md) |
| Skill | edps-model-validatealignment |
| Status | Planned |
| Origin | Written by PRJ-10 T06 |

## Before you start
Two boundaries: one consistent, one with a use case citing an entity that does not exist.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Run the `edps-model-validatealignment` validator with `--root` over both. | The first passes; the second fails with the missing entity named in the report. |
