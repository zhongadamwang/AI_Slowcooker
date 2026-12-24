<!-- Identifier: tc-suite-001 -->
<!-- Last Updated: 2026-12-13 -->

# tc-suite-001: The suite runs every skill's checks and reports each failure with its skill

| Field | Value |
|---|---|
| Category | Functional |
| Process step | [3. Run the suite](../process.md) |
| Skill | edps-integration-testing |
| Status | Planned |
| Origin | Written by PRJ-10 T05 |

## Before you start
The skill suite in `.github/skills`.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Run `python3 .github/skills/edps-integration-testing/scripts/run_suite.py`. | Every check runs; the summary gives passed and total; each failing check names its skill and test. |
