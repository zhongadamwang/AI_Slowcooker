<!-- Identifier: C-04 -->

# 04 - Planning Boundary — Level 1

**Parent Process**: [01 - EDPS Skill Development Process](../collaboration.md)
**Hierarchy Level**: 1
**Decomposed From**: `Planning` (01 - EDPS Skill Development Process)
**Diagram Status**: Generated 2026-12-13 (PRJ-10 T04)
**Source Requirements**: PRJ-10 R-014 to R-019, R-025 to R-028; [target structure](../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md) section 4

## Participants

- **Developer** (actor): Runs the iteration project and asks for this work through Planning.
- **Planning** (actor): The parent skill group in [01](../collaboration.md). It passes the Developer's requests to the AI Assistant and the results back (edps-hierarchy-validation HV-2; PRJ-10 DD-008).
- **AI Assistant** (boundary): The role that runs the skills for the Developer (DD-003).
- **Task Derivation** (control): `edps-plan-derivetasks`.
- **Effort Estimation** (control): `edps-plan-estimateeffort`.
- **Schedule Building** (control): `edps-plan-buildschedule`.
- **Requirements Set** (entity): The project's requirements, goals and scope.
- **Task Breakdown** (entity): `task-breakdown.json/.md` and the task files.
- **Effort Estimate** (entity): `effort-estimates.json/.md` and `estimation-confidence.md`.
- **Project Schedule** (entity): `project-schedule.json/.md`, `critical-path-analysis.md` and `milestone-plan.md`.

## Interaction Diagram

```mermaid
sequenceDiagram
    %% Stereotypes: Developer=actor, Planning=actor | AIAssistant=boundary | TaskDerivation=control, EffortEstimation=control, ScheduleBuilding=control | RequirementsSet=entity, TaskBreakdown=entity, EffortEstimate=entity, ProjectSchedule=entity
    participant Developer@{ "type": "actor", "label": "Developer" }
    participant Planning@{ "type": "actor", "label": "Planning" }

    box Planning
        participant AIAssistant@{ "type": "boundary", "label": "AI Assistant" }
        participant TaskDerivation@{ "type": "control", "label": "Task Derivation" }
        %% Disposition: TaskDerivation → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant EffortEstimation@{ "type": "control", "label": "Effort Estimation" }
        %% Disposition: EffortEstimation → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant ScheduleBuilding@{ "type": "control", "label": "Schedule Building" }
        %% Disposition: ScheduleBuilding → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant RequirementsSet@{ "type": "entity", "label": "Requirements Set" }
        participant TaskBreakdown@{ "type": "entity", "label": "Task Breakdown" }
        participant EffortEstimate@{ "type": "entity", "label": "Effort Estimate" }
        participant ProjectSchedule@{ "type": "entity", "label": "Project Schedule" }
    end

    Developer->>Planning: Plan the work
    Planning->>AIAssistant: Plan the work
    AIAssistant->>TaskDerivation: Derive the tasks
    TaskDerivation->>RequirementsSet: Read requirements, goals and scope
    TaskDerivation->>TaskBreakdown: Write tasks, criteria and dependencies
    AIAssistant->>EffortEstimation: Estimate the tasks
    EffortEstimation->>TaskBreakdown: Read the tasks
    EffortEstimation->>EffortEstimate: Write three-point estimates
    AIAssistant->>ScheduleBuilding: Build the schedule
    ScheduleBuilding->>TaskBreakdown: Read dependencies
    ScheduleBuilding->>EffortEstimate: Read expected durations
    ScheduleBuilding->>ProjectSchedule: Write schedule, critical path and milestones
    AIAssistant-->>Planning: Plan ready for approval
    Planning-->>Developer: Plan ready for approval
```

## Key Interactions

- The Developer's requests reach this level through **Planning**, the parent skill group, which hands them to the AI Assistant (HV-2).
- The three skills run in order; a change to tasks means re-running the estimates and the schedule.
- No dates are invented: without a start date the schedule is in working days and marked uncommitted.
