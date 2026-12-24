<!-- Identifier: tc-github-006 -->
<!-- Last Updated: 2026-12-13 -->

# tc-github-006: Authentication failure error handling

| Field | Value |
|---|---|
| Category | Exception |
| Process step | [3. Publish tasks as issues](../process.md) |
| Skill | edps-github-issue-create-update |
| Status | Planned |
| Origin | Carried from model 01's test case list (before PRJ-10); status as recorded there |

## Before you start
A project with task files and a GitHub repository configured in `github-config.json`, with a test token.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Run `edps-github-issue-create-update` on a case where: authentication failure error handling. | Authentication failure error handling. |
