<!-- Identifier: D-01 -->

# 01 - Project Initialization and Tracking Boundary — Domain Model

**Hierarchy Level**: 1

ProjectRecord and TaskBreakdown are organization master data, defined in [the organization's domain model](../../domain-model.md) and referenced here by name. TaskFile replaces model 01's GitHubIntegration and ProjectManagementSkill classes, which described skills rather than artifacts (PRJ-10 DD-002). SyncDirection is kept from model 01.

## Domain Class Diagram

```mermaid
classDiagram
    class ProjectRecord:::entity
    class TaskBreakdown:::entity
    class TaskFile:::entity {
        +taskId: string
        +title: string
        +status: string
        +acceptanceCriteria: list
        +estimatedEffort: string
        +githubIssue: int
    }
    class StatusReport:::entity {
        +audience: string
        +reportDate: date
        +progress: string
        +forecast: string
        +risks: list
    }
    class GitHubIssue:::entity {
        +number: int
        +title: string
        +state: string
        +labels: list
    }
    class SyncDirection:::enum {
        <<enumeration>>
        LOCAL_TO_GITHUB
        GITHUB_TO_LOCAL
        BIDIRECTIONAL
    }
    ProjectRecord "1" *-- "1..*" TaskFile : tasks
    TaskFile --> TaskBreakdown : generated from
    StatusReport --> ProjectRecord : reports on
    TaskFile "1" --> "0..1" GitHubIssue : published as
    TaskFile --> SyncDirection : synced

    classDef actor fill:#e1f5fe
    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

## Entities

| Class | What it is | Defined | Owner |
|---|---|---|---|
| TaskFile | One task's file | here | PlanningTracking |
| StatusReport | A status report | here | StatusReporting |
| GitHubIssue | An issue on GitHub | here | GitHubIssue |
| SyncDirection | Which way a sync goes (kept from model 01) | here | IssueSync |

## Lifecycles

### TaskFile

```mermaid
stateDiagram-v2
    state "Not Started" as NotStarted
    state "In Progress" as InProgress
    [*] --> NotStarted : (generated from the task breakdown)
    NotStarted --> InProgress : Update status and criteria
    InProgress --> Blocked : Update status and criteria
    Blocked --> InProgress : Update status and criteria
    InProgress --> Completed : Update status and criteria / Update status
    NotStarted --> Completed : Update status
    Completed --> NotStarted : Update status
    Completed --> [*]
```

**Changes without a state change**: Record the issue number

### GitHubIssue

```mermaid
stateDiagram-v2
    [*] --> Open : Store the issue
    Open --> Closed : (closed on GitHub)
    Closed --> Open : (reopened on GitHub)
    Closed --> [*]
```

## Relationships to Other Models

- TaskFile **is generated from** TaskBreakdown ([the organization's domain model](../../domain-model.md)), which [04 Planning](../04/main.md) writes.
- StatusReport **reports on** ProjectRecord ([the organization's domain model](../../domain-model.md)).

## Business Rules

1. Every project has a main.md in every folder it creates, and a registry row in `projects.md`.
2. A task is marked complete only when its acceptance criteria are met.
3. Every figure in the plan comes from a plan-* output.
4. A project's collaboration mode is never inferred: missing means traditional.
5. GitHub credentials stay in the local credentials file and are never committed.
