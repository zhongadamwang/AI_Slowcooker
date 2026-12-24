<!-- Identifier: D-04 -->

# 04 - Planning Boundary — Domain Model

**Hierarchy Level**: 1

RequirementsSet and TaskBreakdown are organization master data, defined in [the organization's domain model](../../domain-model.md) and referenced here by name. Model 01 had no content for this stage before PRJ-10.

## Domain Class Diagram

```mermaid
classDiagram
    class RequirementsSet:::entity
    class TaskBreakdown:::entity
    class EffortEstimate:::entity {
        +taskEstimates: list
        +totalExpectedDays: float
        +confidenceInterval: string
        +historicalDataUsed: bool
    }
    class ProjectSchedule:::entity {
        +startDate: date
        +criticalPath: list
        +buffer: float
        +milestones: list
        +calendarCommitted: bool
    }
    EffortEstimate --> TaskBreakdown : estimates
    ProjectSchedule --> TaskBreakdown : schedules
    ProjectSchedule --> EffortEstimate : uses

    classDef actor fill:#e1f5fe
    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

## Entities

| Class | What it is | Defined | Owner |
|---|---|---|---|
| EffortEstimate | Task and project estimates | here | EffortEstimation |
| ProjectSchedule | Schedule, critical path and milestones | here | ScheduleBuilding |

## Relationships to Other Models

- TaskBreakdown **traces to** RequirementsSet ([the organization's domain model](../../domain-model.md)).
- EffortEstimate **estimates** TaskBreakdown ([the organization's domain model](../../domain-model.md)).
- [01](../01/main.md)'s task files are generated from TaskBreakdown, and its project plan is written from all three.

## Business Rules

1. Every in-scope requirement is covered by at least one task.
2. Every acceptance criterion is testable.
3. Estimates made without historical data are labelled as such and given a wider interval.
4. Every date follows from a stated start date, or the calendar is marked uncommitted.
