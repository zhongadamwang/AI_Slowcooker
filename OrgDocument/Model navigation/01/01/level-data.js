/* Model navigation level data for 01/01: its map and scene data. Written by the build. */
((window.ModelNavigation = window.ModelNavigation || {}).levels = window.ModelNavigation.levels || {})["01/01"] = {
 "folder": "01/01",
 "map": {
  "format": "org-model-map-level",
  "format_version": "3.0",
  "folder": "01/01",
  "model": {
   "id": "edps-skill-development-process/ProjectTracking",
   "name": "Project Initialization and Tracking Boundary",
   "process": "edps-skill-development-process",
   "level": 2,
   "parent": "edps-skill-development-process",
   "children": [],
   "boundary": "edps-skill-development-process#EDPS Skill Development",
   "diagram": "OrgDocument/orgModel/01/01/collaboration.md",
   "domain_model": "OrgDocument/orgModel/01/01/domain-model.md",
   "boundaries": [
    "edps-skill-development-process/ProjectTracking#Project Initialization and Tracking",
    "edps-skill-development-process/ProjectTracking#GitHub"
   ],
   "entities": [
    "edps-skill-development-process/TaskFile",
    "edps-skill-development-process/StatusReport",
    "edps-skill-development-process/GitHubIssue",
    "edps-skill-development-process/ProjectRecord",
    "edps-skill-development-process/TaskBreakdown"
   ],
   "placeholders": [],
   "linked_models": [
    "01",
    "01/04",
    "01/08"
   ],
   "child_boundaries": {}
  },
  "boundaries": [
   {
    "id": "edps-skill-development-process/ProjectTracking#Project Initialization and Tracking",
    "model": "edps-skill-development-process/ProjectTracking",
    "label": "Project Initialization and Tracking",
    "color": null,
    "entities": [
     "edps-skill-development-process/TaskFile",
     "edps-skill-development-process/StatusReport",
     "edps-skill-development-process/ProjectRecord",
     "edps-skill-development-process/TaskBreakdown"
    ],
    "participant_count": 7
   },
   {
    "id": "edps-skill-development-process/ProjectTracking#GitHub",
    "model": "edps-skill-development-process/ProjectTracking",
    "label": "GitHub",
    "color": null,
    "entities": [
     "edps-skill-development-process/GitHubIssue"
    ],
    "participant_count": 2
   }
  ],
  "entities": [
   {
    "id": "edps-skill-development-process/TaskFile",
    "model": "edps-skill-development-process/ProjectTracking",
    "boundary": "edps-skill-development-process/ProjectTracking#Project Initialization and Tracking",
    "name": "Task File",
    "participant": "TaskFile",
    "class": "TaskFile",
    "class_source": "OrgDocument/orgModel/01/01/domain-model.md",
    "properties": [
     {
      "name": "taskId",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "title",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "status",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "acceptanceCriteria",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "estimatedEffort",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "githubIssue",
      "type": "int",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "PlanningTracking",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/StatusReport",
    "model": "edps-skill-development-process/ProjectTracking",
    "boundary": "edps-skill-development-process/ProjectTracking#Project Initialization and Tracking",
    "name": "Status Report",
    "participant": "StatusReport",
    "class": "StatusReport",
    "class_source": "OrgDocument/orgModel/01/01/domain-model.md",
    "properties": [
     {
      "name": "audience",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "reportDate",
      "type": "date",
      "visibility": "public",
      "description": null
     },
     {
      "name": "progress",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "forecast",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "risks",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "StatusReporting",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/GitHubIssue",
    "model": "edps-skill-development-process/ProjectTracking",
    "boundary": "edps-skill-development-process/ProjectTracking#GitHub",
    "name": "GitHub Issue",
    "participant": "GitHubIssue",
    "class": "GitHubIssue",
    "class_source": "OrgDocument/orgModel/01/01/domain-model.md",
    "properties": [
     {
      "name": "number",
      "type": "int",
      "visibility": "public",
      "description": null
     },
     {
      "name": "title",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "state",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "labels",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "GitHubIssue",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/ProjectRecord",
    "model": "edps-skill-development-process/ProjectTracking",
    "boundary": "edps-skill-development-process/ProjectTracking#Project Initialization and Tracking",
    "name": "Project Record",
    "participant": "ProjectRecord",
    "class": "ProjectRecord",
    "class_source": "OrgDocument/orgModel/domain-model.md",
    "properties": [],
    "operations": [],
    "owner": "Organization",
    "placed_under": null,
    "home": ""
   },
   {
    "id": "edps-skill-development-process/TaskBreakdown",
    "model": "edps-skill-development-process/ProjectTracking",
    "boundary": "edps-skill-development-process/ProjectTracking#Project Initialization and Tracking",
    "name": "Task Breakdown",
    "participant": "TaskBreakdown",
    "class": "TaskBreakdown",
    "class_source": "OrgDocument/orgModel/domain-model.md",
    "properties": [],
    "operations": [],
    "owner": "Organization",
    "placed_under": null,
    "home": ""
   }
  ],
  "far_entities": [
   {
    "id": "edps-skill-development-process/AIAgentSkill",
    "model": "edps-skill-development-process",
    "name": "AI Agent Skill",
    "class": "AIAgentSkill"
   },
   {
    "id": "edps-skill-development-process/DomainConcepts",
    "model": "edps-skill-development-process",
    "name": "Domain Concepts",
    "class": "DomainConcepts"
   },
   {
    "id": "edps-skill-development-process/EffortEstimate",
    "model": "edps-skill-development-process/Planning",
    "name": "Effort Estimate",
    "class": "EffortEstimate"
   },
   {
    "id": "edps-skill-development-process/ProjectSchedule",
    "model": "edps-skill-development-process/Planning",
    "name": "Project Schedule",
    "class": "ProjectSchedule"
   },
   {
    "id": "edps-skill-development-process/ProjectState",
    "model": "edps-skill-development-process/OrchestrationMeta",
    "name": "Project State",
    "class": "ProjectState"
   },
   {
    "id": "edps-skill-development-process/RequirementsSet",
    "model": "edps-skill-development-process",
    "name": "Requirements Set",
    "class": "RequirementsSet"
   }
  ],
  "relationships": [
   {
    "id": "edps-skill-development-process/OrchestrationMeta:ProjectState->ProjectRecord:1",
    "model": "edps-skill-development-process/OrchestrationMeta",
    "kind": "association",
    "label": "progress of",
    "source_class": "ProjectState",
    "target_class": "ProjectRecord",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/ProjectState",
    "target_entity": "edps-skill-development-process/ProjectRecord",
    "cross_boundary": true,
    "cross_model": true
   },
   {
    "id": "edps-skill-development-process/Planning:EffortEstimate->TaskBreakdown:1",
    "model": "edps-skill-development-process/Planning",
    "kind": "association",
    "label": "estimates",
    "source_class": "EffortEstimate",
    "target_class": "TaskBreakdown",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/EffortEstimate",
    "target_entity": "edps-skill-development-process/TaskBreakdown",
    "cross_boundary": true,
    "cross_model": true
   },
   {
    "id": "edps-skill-development-process/Planning:ProjectSchedule->TaskBreakdown:1",
    "model": "edps-skill-development-process/Planning",
    "kind": "association",
    "label": "schedules",
    "source_class": "ProjectSchedule",
    "target_class": "TaskBreakdown",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/ProjectSchedule",
    "target_entity": "edps-skill-development-process/TaskBreakdown",
    "cross_boundary": true,
    "cross_model": true
   },
   {
    "id": "edps-skill-development-process/ProjectTracking:ProjectRecord->TaskFile:1",
    "model": "edps-skill-development-process/ProjectTracking",
    "kind": "composition",
    "label": "tasks",
    "source_class": "ProjectRecord",
    "target_class": "TaskFile",
    "source_cardinality": "1",
    "target_cardinality": "1..*",
    "source_entity": "edps-skill-development-process/ProjectRecord",
    "target_entity": "edps-skill-development-process/TaskFile",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/ProjectTracking:StatusReport->ProjectRecord:1",
    "model": "edps-skill-development-process/ProjectTracking",
    "kind": "association",
    "label": "reports on",
    "source_class": "StatusReport",
    "target_class": "ProjectRecord",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/StatusReport",
    "target_entity": "edps-skill-development-process/ProjectRecord",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/ProjectTracking:TaskFile->GitHubIssue:1",
    "model": "edps-skill-development-process/ProjectTracking",
    "kind": "association",
    "label": "published as",
    "source_class": "TaskFile",
    "target_class": "GitHubIssue",
    "source_cardinality": "1",
    "target_cardinality": "0..1",
    "source_entity": "edps-skill-development-process/TaskFile",
    "target_entity": "edps-skill-development-process/GitHubIssue",
    "cross_boundary": true,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/ProjectTracking:TaskFile->SyncDirection:1",
    "model": "edps-skill-development-process/ProjectTracking",
    "kind": "association",
    "label": "synced",
    "source_class": "TaskFile",
    "target_class": "SyncDirection",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/TaskFile",
    "target_entity": null,
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/ProjectTracking:TaskFile->TaskBreakdown:1",
    "model": "edps-skill-development-process/ProjectTracking",
    "kind": "association",
    "label": "generated from",
    "source_class": "TaskFile",
    "target_class": "TaskBreakdown",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/TaskFile",
    "target_entity": "edps-skill-development-process/TaskBreakdown",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process:Developer->ProjectRecord:1",
    "model": "edps-skill-development-process",
    "kind": "association",
    "label": "works in",
    "source_class": "Developer",
    "target_class": "ProjectRecord",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": null,
    "target_entity": "edps-skill-development-process/ProjectRecord",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process:ProjectOwner->ProjectRecord:1",
    "model": "edps-skill-development-process",
    "kind": "association",
    "label": "approves",
    "source_class": "ProjectOwner",
    "target_class": "ProjectRecord",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": null,
    "target_entity": "edps-skill-development-process/ProjectRecord",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "organisation:ProjectRecord->AIAgentSkill:1@edps-skill-development-process",
    "model": "organisation",
    "kind": "association",
    "label": "builds or changes",
    "source_class": "ProjectRecord",
    "target_class": "AIAgentSkill",
    "source_cardinality": "1",
    "target_cardinality": "1..*",
    "source_entity": "edps-skill-development-process/ProjectRecord",
    "target_entity": "edps-skill-development-process/AIAgentSkill",
    "cross_boundary": true,
    "cross_model": true
   },
   {
    "id": "organisation:ProjectRecord->DomainConcepts:1@edps-skill-development-process",
    "model": "organisation",
    "kind": "composition",
    "label": "holds",
    "source_class": "ProjectRecord",
    "target_class": "DomainConcepts",
    "source_cardinality": "1",
    "target_cardinality": "0..1",
    "source_entity": "edps-skill-development-process/ProjectRecord",
    "target_entity": "edps-skill-development-process/DomainConcepts",
    "cross_boundary": true,
    "cross_model": true
   },
   {
    "id": "organisation:ProjectRecord->RequirementsSet:1@edps-skill-development-process",
    "model": "organisation",
    "kind": "composition",
    "label": "holds",
    "source_class": "ProjectRecord",
    "target_class": "RequirementsSet",
    "source_cardinality": "1",
    "target_cardinality": "1",
    "source_entity": "edps-skill-development-process/ProjectRecord",
    "target_entity": "edps-skill-development-process/RequirementsSet",
    "cross_boundary": true,
    "cross_model": true
   },
   {
    "id": "organisation:ProjectRecord->TaskBreakdown:1@edps-skill-development-process",
    "model": "organisation",
    "kind": "composition",
    "label": "holds",
    "source_class": "ProjectRecord",
    "target_class": "TaskBreakdown",
    "source_cardinality": "1",
    "target_cardinality": "1",
    "source_entity": "edps-skill-development-process/ProjectRecord",
    "target_entity": "edps-skill-development-process/TaskBreakdown",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "organisation:TaskBreakdown->RequirementsSet:1@edps-skill-development-process",
    "model": "organisation",
    "kind": "association",
    "label": "traces to",
    "source_class": "TaskBreakdown",
    "target_class": "RequirementsSet",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/TaskBreakdown",
    "target_entity": "edps-skill-development-process/RequirementsSet",
    "cross_boundary": true,
    "cross_model": true
   }
  ],
  "placeholders": [],
  "classes": [
   {
    "class": "GitHubIssue",
    "properties": [
     {
      "name": "number",
      "type": "int",
      "visibility": "public",
      "description": null
     },
     {
      "name": "title",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "state",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "labels",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "StatusReport",
    "properties": [
     {
      "name": "audience",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "reportDate",
      "type": "date",
      "visibility": "public",
      "description": null
     },
     {
      "name": "progress",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "forecast",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "risks",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "SyncDirection",
    "properties": [
     {
      "name": "LOCAL_TO_GITHUB",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "GITHUB_TO_LOCAL",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "BIDIRECTIONAL",
      "type": null,
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "TaskFile",
    "properties": [
     {
      "name": "taskId",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "title",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "status",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "acceptanceCriteria",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "estimatedEffort",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "githubIssue",
      "type": "int",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   }
  ],
  "class_homes": [
   {
    "class": "SyncDirection",
    "process": "edps-skill-development-process",
    "model": "edps-skill-development-process/ProjectTracking"
   }
  ],
  "warnings": []
 },
 "scene": {
  "format": "process-navigator-level",
  "format_version": "2.0",
  "folder": "01/01",
  "scene": {
   "id": "01/01",
   "name": "Project Initialization and Tracking Boundary",
   "process": "01",
   "level": 2,
   "path": "OrgDocument/orgModel/01/01/collaboration.md",
   "parent": {
    "scene": "01",
    "participant": "ProjectTracking"
   },
   "participants": [
    {
     "id": "Developer",
     "label": "Developer",
     "type": "actor",
     "box": null,
     "sub_scene": null,
     "figure": "person",
     "class": null
    },
    {
     "id": "ProjectOwner",
     "label": "Project Owner",
     "type": "actor",
     "box": null,
     "sub_scene": null,
     "figure": "person",
     "class": null
    },
    {
     "id": "ProjectTracking",
     "label": "Project Initialization and Tracking",
     "type": "actor",
     "box": null,
     "sub_scene": null,
     "figure": "team",
     "class": null
    },
    {
     "id": "AIAssistant",
     "label": "AI Assistant",
     "type": "boundary",
     "box": "Project Initialization and Tracking",
     "sub_scene": null,
     "figure": "boundary",
     "class": null
    },
    {
     "id": "ProjectSetup",
     "label": "Project Setup",
     "type": "control",
     "box": "Project Initialization and Tracking",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "PlanningTracking",
     "label": "Planning and Tracking",
     "type": "control",
     "box": "Project Initialization and Tracking",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "StatusReporting",
     "label": "Status Reporting",
     "type": "control",
     "box": "Project Initialization and Tracking",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "IssueCreateUpdate",
     "label": "Issue Create and Update",
     "type": "control",
     "box": "Project Initialization and Tracking",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "IssueSync",
     "label": "Issue Sync",
     "type": "control",
     "box": "Project Initialization and Tracking",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "ProjectRecord",
     "label": "Project Record",
     "type": "entity",
     "box": "Project Initialization and Tracking",
     "sub_scene": null,
     "figure": "entity",
     "class": "ProjectRecord"
    },
    {
     "id": "TaskBreakdown",
     "label": "Task Breakdown",
     "type": "entity",
     "box": "Project Initialization and Tracking",
     "sub_scene": null,
     "figure": "entity",
     "class": "TaskBreakdown"
    },
    {
     "id": "TaskFile",
     "label": "Task File",
     "type": "entity",
     "box": "Project Initialization and Tracking",
     "sub_scene": null,
     "figure": "entity",
     "class": "TaskFile"
    },
    {
     "id": "StatusReport",
     "label": "Status Report",
     "type": "entity",
     "box": "Project Initialization and Tracking",
     "sub_scene": null,
     "figure": "entity",
     "class": "StatusReport"
    },
    {
     "id": "GitHubAPI",
     "label": "GitHub REST API",
     "type": "boundary",
     "box": "GitHub",
     "sub_scene": null,
     "figure": "boundary",
     "class": null
    },
    {
     "id": "GitHubIssue",
     "label": "GitHub Issue",
     "type": "entity",
     "box": "GitHub",
     "sub_scene": null,
     "figure": "entity",
     "class": "GitHubIssue"
    }
   ],
   "boxes": [
    {
     "label": "Project Initialization and Tracking",
     "participants": [
      "AIAssistant",
      "ProjectSetup",
      "PlanningTracking",
      "StatusReporting",
      "IssueCreateUpdate",
      "IssueSync",
      "ProjectRecord",
      "TaskBreakdown",
      "TaskFile",
      "StatusReport"
     ]
    },
    {
     "label": "GitHub",
     "participants": [
      "GitHubAPI",
      "GitHubIssue"
     ]
    }
   ],
   "steps": [
    {
     "from": "ProjectOwner",
     "to": "Developer",
     "text": "Request an improvement",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 0,
     "items": []
    },
    {
     "from": "Developer",
     "to": "ProjectTracking",
     "text": "Start an iteration project",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 1,
     "items": []
    },
    {
     "from": "ProjectTracking",
     "to": "AIAssistant",
     "text": "Start an iteration project",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 2,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "ProjectSetup",
     "text": "Create the project",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 3,
     "items": []
    },
    {
     "from": "ProjectSetup",
     "to": "ProjectRecord",
     "text": "Write folders, metadata and registry row",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 4,
     "items": [
      {
       "entity": "ProjectRecord",
       "class": "ProjectRecord",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "PlanningTracking",
     "text": "Write the plan and tracking",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 5,
     "items": []
    },
    {
     "from": "PlanningTracking",
     "to": "TaskBreakdown",
     "text": "Read tasks, estimates and schedule",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 6,
     "items": [
      {
       "entity": "TaskBreakdown",
       "class": "TaskBreakdown",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "PlanningTracking",
     "to": "ProjectRecord",
     "text": "Write project plan and task tracking",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 7,
     "items": [
      {
       "entity": "ProjectRecord",
       "class": "ProjectRecord",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "IssueCreateUpdate",
     "text": "Publish the tasks",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 8,
     "items": []
    },
    {
     "from": "IssueCreateUpdate",
     "to": "TaskFile",
     "text": "Read the task files",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 9,
     "items": [
      {
       "entity": "TaskFile",
       "class": "TaskFile",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "IssueCreateUpdate",
     "to": "GitHubAPI",
     "text": "Create or update issues",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 10,
     "items": []
    },
    {
     "from": "GitHubAPI",
     "to": "GitHubIssue",
     "text": "Store the issue",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 11,
     "items": [
      {
       "entity": "GitHubIssue",
       "class": "GitHubIssue",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "IssueCreateUpdate",
     "to": "TaskFile",
     "text": "Record the issue number",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 12,
     "items": [
      {
       "entity": "TaskFile",
       "class": "TaskFile",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "Developer",
     "to": "ProjectTracking",
     "text": "Report progress",
     "arrow": "->>",
     "kind": "request",
     "block": "b2",
     "branch": 0,
     "n": 13,
     "items": []
    },
    {
     "from": "ProjectTracking",
     "to": "AIAssistant",
     "text": "Report progress",
     "arrow": "->>",
     "kind": "request",
     "block": "b2",
     "branch": 0,
     "n": 14,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "PlanningTracking",
     "text": "Record the task's status",
     "arrow": "->>",
     "kind": "request",
     "block": "b2",
     "branch": 0,
     "n": 15,
     "items": []
    },
    {
     "from": "PlanningTracking",
     "to": "TaskFile",
     "text": "Update status and criteria",
     "arrow": "->>",
     "kind": "request",
     "block": "b2",
     "branch": 0,
     "n": 16,
     "items": [
      {
       "entity": "TaskFile",
       "class": "TaskFile",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "IssueSync",
     "text": "Sync status from GitHub",
     "arrow": "->>",
     "kind": "request",
     "block": "b3",
     "branch": 0,
     "n": 17,
     "items": []
    },
    {
     "from": "IssueSync",
     "to": "GitHubAPI",
     "text": "Read issue states",
     "arrow": "->>",
     "kind": "request",
     "block": "b3",
     "branch": 0,
     "n": 18,
     "items": []
    },
    {
     "from": "IssueSync",
     "to": "TaskFile",
     "text": "Update status",
     "arrow": "->>",
     "kind": "request",
     "block": "b3",
     "branch": 0,
     "n": 19,
     "items": [
      {
       "entity": "TaskFile",
       "class": "TaskFile",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "StatusReporting",
     "text": "Report status",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 20,
     "items": []
    },
    {
     "from": "StatusReporting",
     "to": "ProjectRecord",
     "text": "Read plan and tracking",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 21,
     "items": [
      {
       "entity": "ProjectRecord",
       "class": "ProjectRecord",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "StatusReporting",
     "to": "StatusReport",
     "text": "Write the report",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 22,
     "items": [
      {
       "entity": "StatusReport",
       "class": "StatusReport",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "ProjectTracking",
     "text": "Report ready",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 23,
     "items": [
      {
       "entity": "TaskFile",
       "class": "TaskFile",
       "role": "carry",
       "written_at": 16
      },
      {
       "entity": "StatusReport",
       "class": "StatusReport",
       "role": "carry",
       "written_at": 22
      }
     ]
    },
    {
     "from": "ProjectTracking",
     "to": "Developer",
     "text": "Report ready",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 24,
     "items": [
      {
       "entity": "TaskFile",
       "class": "TaskFile",
       "role": "carry",
       "written_at": 16
      },
      {
       "entity": "StatusReport",
       "class": "StatusReport",
       "role": "carry",
       "written_at": 22
      }
     ]
    },
    {
     "from": "Developer",
     "to": "ProjectOwner",
     "text": "Share the status report",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 25,
     "items": []
    }
   ],
   "blocks": [
    {
     "id": "b1",
     "kind": "opt",
     "parent": null,
     "parent_branch": null,
     "branches": [
      {
       "label": "Tasks tracked on GitHub",
       "first": 8,
       "last": 12
      }
     ]
    },
    {
     "id": "b2",
     "kind": "loop",
     "parent": null,
     "parent_branch": null,
     "branches": [
      {
       "label": "As tasks progress",
       "first": 13,
       "last": 19
      }
     ]
    },
    {
     "id": "b3",
     "kind": "opt",
     "parent": "b2",
     "parent_branch": 0,
     "branches": [
      {
       "label": "Tasks tracked on GitHub",
       "first": 17,
       "last": 19
      }
     ]
    }
   ],
   "documents": {
    "flow": {
     "path": "OrgDocument/orgModel/01/01/process.md",
     "text": "<!-- Identifier: P-01 -->\n\n# 01 - Project Initialization and Tracking Boundary — Process Flow\n\n**Hierarchy Level**: 1\n\n```mermaid\nflowchart TD\n    A[Owner requests an improvement] --> S1[1. Create the project]\n    S1 --> S2[2. Write the plan and track the tasks]\n    S2 --> Q1{Tasks tracked on GitHub?}\n    Q1 -->|Yes| S3[3. Publish tasks as issues]\n    S3 --> S4[4. Sync status from GitHub]\n    S4 --> S5\n    Q1 -->|No| S5[5. Report status]\n    S5 --> Q2{Project complete?}\n    Q2 -->|No| S2\n    Q2 -->|Yes| Z[Project closed]\n```\n\n## Process Description\n\n### 1. Create the project\nCreate the project folders with a main.md in each, the metadata and the registry row, after the Developer confirms the preview.\n\n**Skill**: edps-project-document-management. **Test cases**: [tc-project-001](test-cases/tc-project-001.md)\n\n### 2. Write the plan and track the tasks\nWrite the project plan from the plan-* outputs and keep each task's status, dates and criteria current.\n\n**Skill**: edps-project-planning-tracking. **Test cases**: [tc-tracking-001](test-cases/tc-tracking-001.md)\n\n### 3. Publish tasks as issues\nCreate a GitHub issue for each task file, or update the one it links to.\n\n**Skill**: edps-github-issue-create-update. **Test cases**: [tc-github-001](test-cases/tc-github-001.md), [tc-github-002](test-cases/tc-github-002.md), [tc-github-006](test-cases/tc-github-006.md)\n\n### 4. Sync status from GitHub\nUpdate local task files from the state of their issues.\n\n**Skill**: edps-github-issue-sync-status. **Test cases**: [tc-github-003](test-cases/tc-github-003.md), [tc-github-004](test-cases/tc-github-004.md), [tc-github-005](test-cases/tc-github-005.md)\n\n### 5. Report status\nWrite a status report for the chosen audience from the plan and tracking.\n\n**Skill**: edps-project-status-reporting. **Test cases**: [tc-status-001](test-cases/tc-status-001.md)\n"
    },
    "domain_model": {
     "path": "OrgDocument/orgModel/01/01/domain-model.md",
     "text": "<!-- Identifier: D-01 -->\n\n# 01 - Project Initialization and Tracking Boundary — Domain Model\n\n**Hierarchy Level**: 1\n\nProjectRecord and TaskBreakdown are organization master data, defined in [the organization's domain model](../../domain-model.md) and referenced here by name. TaskFile replaces model 01's GitHubIntegration and ProjectManagementSkill classes, which described skills rather than artifacts (PRJ-10 DD-002). SyncDirection is kept from model 01.\n\n## Domain Class Diagram\n\n```mermaid\nclassDiagram\n    class ProjectRecord:::entity\n    class TaskBreakdown:::entity\n    class TaskFile:::entity {\n        +taskId: string\n        +title: string\n        +status: string\n        +acceptanceCriteria: list\n        +estimatedEffort: string\n        +githubIssue: int\n    }\n    class StatusReport:::entity {\n        +audience: string\n        +reportDate: date\n        +progress: string\n        +forecast: string\n        +risks: list\n    }\n    class GitHubIssue:::entity {\n        +number: int\n        +title: string\n        +state: string\n        +labels: list\n    }\n    class SyncDirection:::enum {\n        <<enumeration>>\n        LOCAL_TO_GITHUB\n        GITHUB_TO_LOCAL\n        BIDIRECTIONAL\n    }\n    ProjectRecord \"1\" *-- \"1..*\" TaskFile : tasks\n    TaskFile --> TaskBreakdown : generated from\n    StatusReport --> ProjectRecord : reports on\n    TaskFile \"1\" --> \"0..1\" GitHubIssue : published as\n    TaskFile --> SyncDirection : synced\n\n    classDef actor fill:#e1f5fe\n    classDef entity fill:#f3e5f5\n    classDef enum fill:#fff3e0\n    classDef ai fill:#e8f5e8\n```\n\n## Entities\n\n| Class | What it is | Defined | Owner |\n|---|---|---|---|\n| TaskFile | One task's file | here | PlanningTracking |\n| StatusReport | A status report | here | StatusReporting |\n| GitHubIssue | An issue on GitHub | here | GitHubIssue |\n| SyncDirection | Which way a sync goes (kept from model 01) | here | IssueSync |\n\n## Lifecycles\n\n### TaskFile\n\n```mermaid\nstateDiagram-v2\n    state \"Not Started\" as NotStarted\n    state \"In Progress\" as InProgress\n    [*] --> NotStarted : (generated from the task breakdown)\n    NotStarted --> InProgress : Update status and criteria\n    InProgress --> Blocked : Update status and criteria\n    Blocked --> InProgress : Update status and criteria\n    InProgress --> Completed : Update status and criteria / Update status\n    NotStarted --> Completed : Update status\n    Completed --> NotStarted : Update status\n    Completed --> [*]\n```\n\n**Changes without a state change**: Record the issue number\n\n### GitHubIssue\n\n```mermaid\nstateDiagram-v2\n    [*] --> Open : Store the issue\n    Open --> Closed : (closed on GitHub)\n    Closed --> Open : (reopened on GitHub)\n    Closed --> [*]\n```\n\n## Relationships to Other Models\n\n- TaskFile **is generated from** TaskBreakdown ([the organization's domain model](../../domain-model.md)), which [04 Planning](../04/main.md) writes.\n- StatusReport **reports on** ProjectRecord ([the organization's domain model](../../domain-model.md)).\n\n## Business Rules\n\n1. Every project has a main.md in every folder it creates, and a registry row in `projects.md`.\n2. A task is marked complete only when its acceptance criteria are met.\n3. Every figure in the plan comes from a plan-* output.\n4. A project's collaboration mode is never inferred: missing means traditional.\n5. GitHub credentials stay in the local credentials file and are never committed.\n"
    }
   }
  },
  "processes": [],
  "shared": [
   "ProjectRecord",
   "TaskBreakdown"
  ],
  "warnings": []
 }
};
