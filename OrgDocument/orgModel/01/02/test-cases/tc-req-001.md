<!-- Identifier: tc-req-001 -->
<!-- Last Updated: 2026-12-13 -->

# tc-req-001: Infrastructure and implementation detail is removed or reclassified before ingestion

| Field | Value |
|---|---|
| Category | Functional |
| Process step | [1. Sanitize the source](../process.md) |
| Skill | edps-requirements-sanitize |
| Status | Planned |
| Origin | Written by PRJ-10 T04 |

## Before you start
A source that mixes business needs with server names and past implementation choices.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Run `edps-requirements-sanitize`. | `sanitized-requirements.md` keeps the business needs; `sanitization-report.md` lists each removed or reclassified item with its reason. |
