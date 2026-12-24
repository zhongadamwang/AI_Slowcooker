<!-- Identifier: tc-req-003 -->
<!-- Last Updated: 2026-12-13 -->

# tc-req-003: A re-ingest keeps existing requirement ids

| Field | Value |
|---|---|
| Category | Functional |
| Process step | [2. Ingest the requirements](../process.md) |
| Skill | edps-requirements-ingest |
| Status | Planned |
| Origin | Written by PRJ-10 T04 |

## Before you start
A project with `requirements.json` and one new source document.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Re-run `edps-requirements-ingest` with the new source. | Existing ids are unchanged; new requirements get the next unused numbers. |
