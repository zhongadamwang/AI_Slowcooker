<!-- Identifier: C-01 -->

# 01 - Project Initialization and Tracking Boundary — Level 1

**Parent Process**: [01 - EDPS Skill Development Process](../collaboration.md)
**Hierarchy Level**: 1
**Decomposed From**: `ProjectTracking` (01 - EDPS Skill Development Process)
**Diagram Status**: Generated 2026-12-13 (PRJ-10 T04)
**Source Requirements**: PRJ-10 R-014 to R-019, R-025 to R-028; [target structure](../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md) section 4

## Participants

- **Developer** (actor): Runs the iteration project and asks for this work through Project Initialization and Tracking.
- **Project Initialization and Tracking** (actor): The parent skill group in [01](../collaboration.md). It passes the Developer's requests to the AI Assistant and the results back (edps-hierarchy-validation HV-2; PRJ-10 DD-008).
- **Project Owner** (actor): Asks for the work and reads the status reports, through the Developer.
- **AI Assistant** (boundary): The role that runs the skills for the Developer (DD-003).
- **Project Setup** (control): `edps-project-document-management`: creates the project folders and metadata.
- **Planning and Tracking** (control): `edps-project-planning-tracking`: writes the plan and keeps task status current.
- **Status Reporting** (control): `edps-project-status-reporting`: writes a status report for an audience.
- **Issue Create and Update** (control): `edps-github-issue-create-update`: creates or updates GitHub issues from task files.
- **Issue Sync** (control): `edps-github-issue-sync-status`: updates task files from their GitHub issues.
- **Project Record** (entity): The project folder, plan, tracking and metadata.
- **Task Breakdown** (entity): The tasks, estimates and schedule from Planning.
- **Task File** (entity): One `tasks/T##-[slug].md` file.
- **Status Report** (entity): A status report for a chosen audience.
- **GitHub REST API** (boundary): GitHub's API, the edge of the external system.
- **GitHub Issue** (entity): An issue in the project's GitHub repository.

## Interaction Diagram

```mermaid
sequenceDiagram
    %% Stereotypes: Developer=actor, ProjectOwner=actor, ProjectTracking=actor | AIAssistant=boundary, GitHubAPI=boundary | ProjectSetup=control, PlanningTracking=control, StatusReporting=control, IssueCreateUpdate=control, IssueSync=control | ProjectRecord=entity, TaskBreakdown=entity, TaskFile=entity, StatusReport=entity, GitHubIssue=entity
    participant Developer@{ "type": "actor", "label": "Developer" }
    participant ProjectOwner@{ "type": "actor", "label": "Project Owner" }
    participant ProjectTracking@{ "type": "actor", "label": "Project Initialization and Tracking" }

    box Project Initialization and Tracking
        participant AIAssistant@{ "type": "boundary", "label": "AI Assistant" }
        participant ProjectSetup@{ "type": "control", "label": "Project Setup" }
        %% Disposition: ProjectSetup → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant PlanningTracking@{ "type": "control", "label": "Planning and Tracking" }
        %% Disposition: PlanningTracking → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant StatusReporting@{ "type": "control", "label": "Status Reporting" }
        %% Disposition: StatusReporting → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant IssueCreateUpdate@{ "type": "control", "label": "Issue Create and Update" }
        %% Disposition: IssueCreateUpdate → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant IssueSync@{ "type": "control", "label": "Issue Sync" }
        %% Disposition: IssueSync → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant ProjectRecord@{ "type": "entity", "label": "Project Record" }
        participant TaskBreakdown@{ "type": "entity", "label": "Task Breakdown" }
        participant TaskFile@{ "type": "entity", "label": "Task File" }
        participant StatusReport@{ "type": "entity", "label": "Status Report" }
    end

    box GitHub
        participant GitHubAPI@{ "type": "boundary", "label": "GitHub REST API" }
        participant GitHubIssue@{ "type": "entity", "label": "GitHub Issue" }
    end

    ProjectOwner->>Developer: Request an improvement
    Developer->>ProjectTracking: Start an iteration project
    ProjectTracking->>AIAssistant: Start an iteration project
    AIAssistant->>ProjectSetup: Create the project
    ProjectSetup->>ProjectRecord: Write folders, metadata and registry row
    AIAssistant->>PlanningTracking: Write the plan and tracking
    PlanningTracking->>TaskBreakdown: Read tasks, estimates and schedule
    PlanningTracking->>ProjectRecord: Write project plan and task tracking
    opt Tasks tracked on GitHub
        AIAssistant->>IssueCreateUpdate: Publish the tasks
        IssueCreateUpdate->>TaskFile: Read the task files
        IssueCreateUpdate->>GitHubAPI: Create or update issues
        GitHubAPI->>GitHubIssue: Store the issue
        IssueCreateUpdate->>TaskFile: Record the issue number
    end
    loop As tasks progress
        Developer->>ProjectTracking: Report progress
        ProjectTracking->>AIAssistant: Report progress
        AIAssistant->>PlanningTracking: Record the task's status
        PlanningTracking->>TaskFile: Update status and criteria
        opt Tasks tracked on GitHub
            AIAssistant->>IssueSync: Sync status from GitHub
            IssueSync->>GitHubAPI: Read issue states
            IssueSync->>TaskFile: Update status
        end
    end
    AIAssistant->>StatusReporting: Report status
    StatusReporting->>ProjectRecord: Read plan and tracking
    StatusReporting->>StatusReport: Write the report
    AIAssistant-->>ProjectTracking: Report ready
    ProjectTracking-->>Developer: Report ready
    Developer->>ProjectOwner: Share the status report
```

## Key Interactions

- The Developer's requests reach this level through **Project Initialization and Tracking**, the parent skill group, which hands them to the AI Assistant (HV-2).
- **Project Setup** runs once per project; **Planning and Tracking** runs whenever a task starts, finishes or is blocked.
- GitHub is optional and reached only through its REST API; the token stays in the local credentials file and is never committed.
- The Project Owner hears about progress only through the Developer.
