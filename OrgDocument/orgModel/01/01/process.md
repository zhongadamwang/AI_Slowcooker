<!-- Identifier: P-01 -->

# 01 - Project Initialization and Tracking Boundary — Process Flow

**Hierarchy Level**: 1

```mermaid
flowchart TD
    A[Owner requests an improvement] --> S1[1. Create the project]
    S1 --> S2[2. Write the plan and track the tasks]
    S2 --> Q1{Tasks tracked on GitHub?}
    Q1 -->|Yes| S3[3. Publish tasks as issues]
    S3 --> S4[4. Sync status from GitHub]
    S4 --> S5
    Q1 -->|No| S5[5. Report status]
    S5 --> Q2{Project complete?}
    Q2 -->|No| S2
    Q2 -->|Yes| Z[Project closed]
```

## Process Description

### 1. Create the project
Create the project folders with a main.md in each, the metadata and the registry row, after the Developer confirms the preview.

**Skill**: edps-project-document-management. **Test cases**: [tc-project-001](test-cases/tc-project-001.md)

### 2. Write the plan and track the tasks
Write the project plan from the plan-* outputs and keep each task's status, dates and criteria current.

**Skill**: edps-project-planning-tracking. **Test cases**: [tc-tracking-001](test-cases/tc-tracking-001.md)

### 3. Publish tasks as issues
Create a GitHub issue for each task file, or update the one it links to.

**Skill**: edps-github-issue-create-update. **Test cases**: [tc-github-001](test-cases/tc-github-001.md), [tc-github-002](test-cases/tc-github-002.md), [tc-github-006](test-cases/tc-github-006.md)

### 4. Sync status from GitHub
Update local task files from the state of their issues.

**Skill**: edps-github-issue-sync-status. **Test cases**: [tc-github-003](test-cases/tc-github-003.md), [tc-github-004](test-cases/tc-github-004.md), [tc-github-005](test-cases/tc-github-005.md)

### 5. Report status
Write a status report for the chosen audience from the plan and tracking.

**Skill**: edps-project-status-reporting. **Test cases**: [tc-status-001](test-cases/tc-status-001.md)
