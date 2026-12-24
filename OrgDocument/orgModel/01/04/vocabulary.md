<!-- Identifier: V-04 -->

# 04 - Planning Boundary — Vocabulary

Terms used in this folder. Terms shared across the stages (Developer, AI Assistant, Org Model and the other top-level artifacts) are also defined in [model 01's vocabulary](../vocabulary.md).

| Term | Definition | Synonyms | Notes |
|---|---|---|---|
| **Developer** | Runs the iteration project |  | Actor; see model 01 |
| **Planning** | The parent skill group (participant `Planning` in 01), which passes the Developer's requests to this level |  | Actor; HV-2, DD-008 |
| **AI Assistant** | The role that runs the skills for the Developer |  | Boundary; DD-003 |
| **Task Derivation** | Breaking requirements into tasks with `edps-plan-derivetasks` |  | Control |
| **Effort Estimation** | Estimating tasks with `edps-plan-estimateeffort` |  | Control |
| **Schedule Building** | Building the schedule with `edps-plan-buildschedule` |  | Control |
| **Requirements Set** | A project's requirements and goals |  | Class RequirementsSet; model 01 |
| **Task Breakdown** | A project's tasks, criteria and dependencies |  | Class TaskBreakdown; model 01 |
| **Effort Estimate** | Three-point estimates per task and a project total with an interval | PERT estimate | Class EffortEstimate |
| **Project Schedule** | Task dates, critical path, buffer and milestones |  | Class ProjectSchedule |
| **Critical Path** | The chain of tasks with no slack, which sets the finish date |  |  |
| **Adaptive Planning** | Re-running the planning skills when tasks or estimates change, rather than adjusting by hand |  |  |
