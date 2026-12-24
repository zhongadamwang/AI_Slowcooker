<!-- Identifier: tc-req-002 -->
<!-- Last Updated: 2026-12-13 -->

# tc-req-002: Each requirement is atomic, tagged and traced to its place in the source

| Field | Value |
|---|---|
| Category | Functional |
| Process step | [2. Ingest the requirements](../process.md) |
| Skill | edps-requirements-ingest |
| Status | Planned |
| Origin | Written by PRJ-10 T04 |

## Before you start
A project with source documents in `artifacts/Source Materials/`.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Run `edps-requirements-ingest`, then its gate. | `requirements.json/.md` agree; every entry has an R- id, source file, location, tags and confidence; the gate passes. |
