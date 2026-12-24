<!-- Identifier: V-01 -->

# 01 - Project Initialization and Tracking Boundary — Vocabulary

Terms used in this folder. Terms shared across the stages (Developer, AI Assistant, Org Model and the other top-level artifacts) are also defined in [model 01's vocabulary](../vocabulary.md).

| Term | Definition | Synonyms | Notes |
|---|---|---|---|
| **Developer** | Runs the iteration project |  | Actor; see model 01 |
| **Project Initialization and Tracking** | The parent skill group (participant `ProjectTracking` in 01), which passes the Developer's requests to this level |  | Actor; HV-2, DD-008 |
| **AI Assistant** | The role that runs the skills for the Developer |  | Boundary; DD-003 |
| **Project Owner** | Asks for improvements and reads status reports |  | Actor; see model 01 |
| **Project Setup** | Creating a project with `edps-project-document-management` |  | Control |
| **Planning and Tracking** | Writing the plan and recording task progress with `edps-project-planning-tracking` |  | Control |
| **Status Reporting** | Writing status reports with `edps-project-status-reporting` |  | Control |
| **Issue Create and Update** | Publishing task files as GitHub issues with `edps-github-issue-create-update` |  | Control |
| **Issue Sync** | Updating task files from GitHub issues with `edps-github-issue-sync-status` | GitHub Issue Sync | Control |
| **Project Record** | A project's folders, plan, tracking and metadata |  | Class ProjectRecord; model 01 |
| **Task Breakdown** | A project's tasks, estimates and schedule |  | Class TaskBreakdown; model 01 |
| **Task File** | One task's Markdown file in `tasks/` | Local task file | Class TaskFile |
| **Status Report** | A report of a project's progress, forecast and risks for one audience |  | Class StatusReport |
| **GitHub REST API** | The API through which the skills read and write GitHub issues |  | Boundary of the GitHub system |
| **GitHub Issue** | An issue in the project's GitHub repository |  | Class GitHubIssue |
| **Sync Direction** | Which way a sync goes: local to GitHub, GitHub to local, or both |  | Class SyncDirection |
| **Collaboration Mode** | Solo or traditional: whether the Developer may self-attest approvals |  | In project-metadata.json |
| **Project Archetype** | Flat, standard or hierarchical: the folder layout of a project |  |  |
