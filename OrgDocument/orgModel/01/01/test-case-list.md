<!-- Identifier: T-01 -->

# 01 - Project Initialization and Tracking Boundary — Test Case List

At least one test case per process step ([process.md](process.md)). The tc-github cases were listed in model 01 before PRJ-10 and keep their ids and status; their files are new.

| Test Case ID | Title | Process step | Type | Status |
|---|---|---|---|---|
| [tc-project-001](test-cases/tc-project-001.md) | A new project gets its folder tree, metadata and registry row | 1. Create the project | Process | Planned |
| [tc-tracking-001](test-cases/tc-tracking-001.md) | The plan and tracking document follow from the plan-* outputs, and a finished task is ticked only when its criteria are met | 2. Write the plan and track the tasks | Process | Planned |
| [tc-github-001](test-cases/tc-github-001.md) | Create GitHub Issue from new local task file | 3. Publish tasks as issues | Functional | Planned |
| [tc-github-002](test-cases/tc-github-002.md) | Update existing GitHub Issue when local task is modified | 3. Publish tasks as issues | Functional | Planned |
| [tc-github-003](test-cases/tc-github-003.md) | Sync open/closed state from GitHub Issue to local task status | 4. Sync status from GitHub | Functional | Planned |
| [tc-github-004](test-cases/tc-github-004.md) | Preserve local task frontmatter format during sync | 4. Sync status from GitHub | Data | Planned |
| [tc-github-005](test-cases/tc-github-005.md) | Handle GitHub API rate limit with exponential backoff | 4. Sync status from GitHub | Integration | Planned |
| [tc-github-006](test-cases/tc-github-006.md) | Authentication failure error handling | 3. Publish tasks as issues | Exception | Planned |
| [tc-status-001](test-cases/tc-status-001.md) | A status report for an executive gives progress, forecast and risks from the tracking data | 5. Report status | Functional | Planned |
