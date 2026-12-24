<!-- Identifier: tc-github-005 -->
<!-- Last Updated: 2026-12-13 -->

# tc-github-005: Handle GitHub API rate limit with exponential backoff

| Field | Value |
|---|---|
| Category | Integration |
| Process step | [4. Sync status from GitHub](../process.md) |
| Skill | edps-github-issue-sync-status |
| Status | Planned |
| Origin | Carried from model 01's test case list (before PRJ-10); status as recorded there |

## Before you start
A project with task files and a GitHub repository configured in `github-config.json`, with a test token.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Run `edps-github-issue-sync-status` on a case where: handle GitHub API rate limit with exponential backoff. | Handle GitHub API rate limit with exponential backoff. |
