/* Model navigation level data for 01/04: its map and scene data. Written by the build. */
((window.ModelNavigation = window.ModelNavigation || {}).levels = window.ModelNavigation.levels || {})["01/04"] = {
 "folder": "01/04",
 "map": {
  "format": "org-model-map-level",
  "format_version": "3.0",
  "folder": "01/04",
  "model": {
   "id": "edps-skill-development-process/Planning",
   "name": "Planning Boundary",
   "process": "edps-skill-development-process",
   "level": 2,
   "parent": "edps-skill-development-process",
   "children": [],
   "boundary": "edps-skill-development-process#EDPS Skill Development",
   "diagram": "OrgDocument/orgModel/01/04/collaboration.md",
   "domain_model": "OrgDocument/orgModel/01/04/domain-model.md",
   "boundaries": [
    "edps-skill-development-process/Planning#Planning"
   ],
   "entities": [
    "edps-skill-development-process/EffortEstimate",
    "edps-skill-development-process/ProjectSchedule",
    "edps-skill-development-process/RequirementsSet",
    "edps-skill-development-process/TaskBreakdown"
   ],
   "placeholders": [],
   "linked_models": [
    "01",
    "01/01",
    "01/02",
    "01/05/02"
   ],
   "child_boundaries": {}
  },
  "boundaries": [
   {
    "id": "edps-skill-development-process/Planning#Planning",
    "model": "edps-skill-development-process/Planning",
    "label": "Planning",
    "color": null,
    "entities": [
     "edps-skill-development-process/EffortEstimate",
     "edps-skill-development-process/ProjectSchedule",
     "edps-skill-development-process/RequirementsSet",
     "edps-skill-development-process/TaskBreakdown"
    ],
    "participant_count": 5
   }
  ],
  "entities": [
   {
    "id": "edps-skill-development-process/EffortEstimate",
    "model": "edps-skill-development-process/Planning",
    "boundary": "edps-skill-development-process/Planning#Planning",
    "name": "Effort Estimate",
    "participant": "EffortEstimate",
    "class": "EffortEstimate",
    "class_source": "OrgDocument/orgModel/01/04/domain-model.md",
    "properties": [
     {
      "name": "taskEstimates",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "totalExpectedDays",
      "type": "float",
      "visibility": "public",
      "description": null
     },
     {
      "name": "confidenceInterval",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "historicalDataUsed",
      "type": "bool",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "EffortEstimation",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/ProjectSchedule",
    "model": "edps-skill-development-process/Planning",
    "boundary": "edps-skill-development-process/Planning#Planning",
    "name": "Project Schedule",
    "participant": "ProjectSchedule",
    "class": "ProjectSchedule",
    "class_source": "OrgDocument/orgModel/01/04/domain-model.md",
    "properties": [
     {
      "name": "startDate",
      "type": "date",
      "visibility": "public",
      "description": null
     },
     {
      "name": "criticalPath",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "buffer",
      "type": "float",
      "visibility": "public",
      "description": null
     },
     {
      "name": "milestones",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "calendarCommitted",
      "type": "bool",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "ScheduleBuilding",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/RequirementsSet",
    "model": "edps-skill-development-process/Planning",
    "boundary": "edps-skill-development-process/Planning#Planning",
    "name": "Requirements Set",
    "participant": "RequirementsSet",
    "class": "RequirementsSet",
    "class_source": "OrgDocument/orgModel/domain-model.md",
    "properties": [],
    "operations": [],
    "owner": "Organization",
    "placed_under": null,
    "home": ""
   },
   {
    "id": "edps-skill-development-process/TaskBreakdown",
    "model": "edps-skill-development-process/Planning",
    "boundary": "edps-skill-development-process/Planning#Planning",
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
    "id": "edps-skill-development-process/DomainConcepts",
    "model": "edps-skill-development-process",
    "name": "Domain Concepts",
    "class": "DomainConcepts"
   },
   {
    "id": "edps-skill-development-process/ProjectRecord",
    "model": "edps-skill-development-process",
    "name": "Project Record",
    "class": "ProjectRecord"
   },
   {
    "id": "edps-skill-development-process/ScopeAnalysis",
    "model": "edps-skill-development-process/RequirementsProcessing",
    "name": "Scope Analysis",
    "class": "ScopeAnalysis"
   },
   {
    "id": "edps-skill-development-process/TaskFile",
    "model": "edps-skill-development-process/ProjectTracking",
    "name": "Task File",
    "class": "TaskFile"
   },
   {
    "id": "edps-skill-development-process/UseCaseModel",
    "model": "edps-skill-development-process/UseCaseUIModeling",
    "name": "Use-Case Model",
    "class": "UseCaseModel"
   },
   {
    "id": "edps-skill-development-process/W5HAnalysis",
    "model": "edps-skill-development-process/RequirementsProcessing",
    "name": "W5H Analysis",
    "class": "W5HAnalysis"
   }
  ],
  "relationships": [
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
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/Planning:ProjectSchedule->EffortEstimate:1",
    "model": "edps-skill-development-process/Planning",
    "kind": "association",
    "label": "uses",
    "source_class": "ProjectSchedule",
    "target_class": "EffortEstimate",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/ProjectSchedule",
    "target_entity": "edps-skill-development-process/EffortEstimate",
    "cross_boundary": false,
    "cross_model": false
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
    "cross_boundary": true,
    "cross_model": true
   },
   {
    "id": "edps-skill-development-process/RequirementsProcessing:RequirementsSet->Requirement:1",
    "model": "edps-skill-development-process/RequirementsProcessing",
    "kind": "composition",
    "label": "holds",
    "source_class": "RequirementsSet",
    "target_class": "Requirement",
    "source_cardinality": "1",
    "target_cardinality": "1..*",
    "source_entity": "edps-skill-development-process/RequirementsSet",
    "target_entity": null,
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/RequirementsProcessing:ScopeAnalysis->RequirementsSet:1",
    "model": "edps-skill-development-process/RequirementsProcessing",
    "kind": "association",
    "label": "analyses",
    "source_class": "ScopeAnalysis",
    "target_class": "RequirementsSet",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/ScopeAnalysis",
    "target_entity": "edps-skill-development-process/RequirementsSet",
    "cross_boundary": true,
    "cross_model": true
   },
   {
    "id": "edps-skill-development-process/RequirementsProcessing:W5HAnalysis->RequirementsSet:1",
    "model": "edps-skill-development-process/RequirementsProcessing",
    "kind": "association",
    "label": "analyses",
    "source_class": "W5HAnalysis",
    "target_class": "RequirementsSet",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/W5HAnalysis",
    "target_entity": "edps-skill-development-process/RequirementsSet",
    "cross_boundary": true,
    "cross_model": true
   },
   {
    "id": "edps-skill-development-process/UseCaseUIModeling:UseCaseModel->RequirementsSet:1",
    "model": "edps-skill-development-process/UseCaseUIModeling",
    "kind": "association",
    "label": "traces to",
    "source_class": "UseCaseModel",
    "target_class": "RequirementsSet",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/UseCaseModel",
    "target_entity": "edps-skill-development-process/RequirementsSet",
    "cross_boundary": true,
    "cross_model": true
   },
   {
    "id": "organisation:DomainConcepts->RequirementsSet:1@edps-skill-development-process",
    "model": "organisation",
    "kind": "association",
    "label": "extracted from",
    "source_class": "DomainConcepts",
    "target_class": "RequirementsSet",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/DomainConcepts",
    "target_entity": "edps-skill-development-process/RequirementsSet",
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
    "cross_boundary": true,
    "cross_model": true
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
    "cross_boundary": false,
    "cross_model": false
   }
  ],
  "placeholders": [],
  "classes": [
   {
    "class": "EffortEstimate",
    "properties": [
     {
      "name": "taskEstimates",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "totalExpectedDays",
      "type": "float",
      "visibility": "public",
      "description": null
     },
     {
      "name": "confidenceInterval",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "historicalDataUsed",
      "type": "bool",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "ProjectSchedule",
    "properties": [
     {
      "name": "startDate",
      "type": "date",
      "visibility": "public",
      "description": null
     },
     {
      "name": "criticalPath",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "buffer",
      "type": "float",
      "visibility": "public",
      "description": null
     },
     {
      "name": "milestones",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "calendarCommitted",
      "type": "bool",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   }
  ],
  "class_homes": [
   {
    "class": "Requirement",
    "process": "edps-skill-development-process",
    "model": "edps-skill-development-process/RequirementsProcessing"
   }
  ],
  "warnings": []
 },
 "scene": {
  "format": "process-navigator-level",
  "format_version": "2.0",
  "folder": "01/04",
  "scene": {
   "id": "01/04",
   "name": "Planning Boundary",
   "process": "01",
   "level": 2,
   "path": "OrgDocument/orgModel/01/04/collaboration.md",
   "parent": {
    "scene": "01",
    "participant": "Planning"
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
     "id": "Planning",
     "label": "Planning",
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
     "box": "Planning",
     "sub_scene": null,
     "figure": "boundary",
     "class": null
    },
    {
     "id": "TaskDerivation",
     "label": "Task Derivation",
     "type": "control",
     "box": "Planning",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "EffortEstimation",
     "label": "Effort Estimation",
     "type": "control",
     "box": "Planning",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "ScheduleBuilding",
     "label": "Schedule Building",
     "type": "control",
     "box": "Planning",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "RequirementsSet",
     "label": "Requirements Set",
     "type": "entity",
     "box": "Planning",
     "sub_scene": null,
     "figure": "entity",
     "class": "RequirementsSet"
    },
    {
     "id": "TaskBreakdown",
     "label": "Task Breakdown",
     "type": "entity",
     "box": "Planning",
     "sub_scene": null,
     "figure": "entity",
     "class": "TaskBreakdown"
    },
    {
     "id": "EffortEstimate",
     "label": "Effort Estimate",
     "type": "entity",
     "box": "Planning",
     "sub_scene": null,
     "figure": "entity",
     "class": "EffortEstimate"
    },
    {
     "id": "ProjectSchedule",
     "label": "Project Schedule",
     "type": "entity",
     "box": "Planning",
     "sub_scene": null,
     "figure": "entity",
     "class": "ProjectSchedule"
    }
   ],
   "boxes": [
    {
     "label": "Planning",
     "participants": [
      "AIAssistant",
      "TaskDerivation",
      "EffortEstimation",
      "ScheduleBuilding",
      "RequirementsSet",
      "TaskBreakdown",
      "EffortEstimate",
      "ProjectSchedule"
     ]
    }
   ],
   "steps": [
    {
     "from": "Developer",
     "to": "Planning",
     "text": "Plan the work",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 0,
     "items": []
    },
    {
     "from": "Planning",
     "to": "AIAssistant",
     "text": "Plan the work",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 1,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "TaskDerivation",
     "text": "Derive the tasks",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 2,
     "items": []
    },
    {
     "from": "TaskDerivation",
     "to": "RequirementsSet",
     "text": "Read requirements, goals and scope",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 3,
     "items": [
      {
       "entity": "RequirementsSet",
       "class": "RequirementsSet",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "TaskDerivation",
     "to": "TaskBreakdown",
     "text": "Write tasks, criteria and dependencies",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 4,
     "items": [
      {
       "entity": "TaskBreakdown",
       "class": "TaskBreakdown",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "EffortEstimation",
     "text": "Estimate the tasks",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 5,
     "items": []
    },
    {
     "from": "EffortEstimation",
     "to": "TaskBreakdown",
     "text": "Read the tasks",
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
     "from": "EffortEstimation",
     "to": "EffortEstimate",
     "text": "Write three-point estimates",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 7,
     "items": [
      {
       "entity": "EffortEstimate",
       "class": "EffortEstimate",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "ScheduleBuilding",
     "text": "Build the schedule",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 8,
     "items": []
    },
    {
     "from": "ScheduleBuilding",
     "to": "TaskBreakdown",
     "text": "Read dependencies",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 9,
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
     "from": "ScheduleBuilding",
     "to": "EffortEstimate",
     "text": "Read expected durations",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 10,
     "items": [
      {
       "entity": "EffortEstimate",
       "class": "EffortEstimate",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "ScheduleBuilding",
     "to": "ProjectSchedule",
     "text": "Write schedule, critical path and milestones",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 11,
     "items": [
      {
       "entity": "ProjectSchedule",
       "class": "ProjectSchedule",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "Planning",
     "text": "Plan ready for approval",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 12,
     "items": [
      {
       "entity": "TaskBreakdown",
       "class": "TaskBreakdown",
       "role": "carry",
       "written_at": 4
      },
      {
       "entity": "EffortEstimate",
       "class": "EffortEstimate",
       "role": "carry",
       "written_at": 7
      },
      {
       "entity": "ProjectSchedule",
       "class": "ProjectSchedule",
       "role": "carry",
       "written_at": 11
      }
     ]
    },
    {
     "from": "Planning",
     "to": "Developer",
     "text": "Plan ready for approval",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 13,
     "items": [
      {
       "entity": "TaskBreakdown",
       "class": "TaskBreakdown",
       "role": "carry",
       "written_at": 4
      },
      {
       "entity": "EffortEstimate",
       "class": "EffortEstimate",
       "role": "carry",
       "written_at": 7
      },
      {
       "entity": "ProjectSchedule",
       "class": "ProjectSchedule",
       "role": "carry",
       "written_at": 11
      }
     ]
    }
   ],
   "blocks": [],
   "documents": {
    "flow": {
     "path": "OrgDocument/orgModel/01/04/process.md",
     "text": "<!-- Identifier: P-04 -->\n\n# 04 - Planning Boundary — Process Flow\n\n**Hierarchy Level**: 1\n\n```mermaid\nflowchart TD\n    A[Requirements and goals ready] --> S1[1. Derive the tasks]\n    S1 --> S2[2. Estimate the effort]\n    S2 --> S3[3. Build the schedule]\n    S3 --> Q1{Meets the required date?}\n    Q1 -->|No, scope or staffing changes| S1\n    Q1 -->|Yes| Z[Plan ready for approval]\n```\n\n## Process Description\n\n### 1. Derive the tasks\nBreak the requirements into tasks with testable acceptance criteria, dependencies and requirement ids.\n\n**Skill**: edps-plan-derivetasks. **Test cases**: [tc-plan-001](test-cases/tc-plan-001.md)\n\n### 2. Estimate the effort\nGive each task a three-point estimate with its risks and confidence, and total them with an interval.\n\n**Skill**: edps-plan-estimateeffort. **Test cases**: [tc-plan-002](test-cases/tc-plan-002.md)\n\n### 3. Build the schedule\nCompute starts, finishes, slack and the critical path, fit to the people available, and set buffer and milestones.\n\n**Skill**: edps-plan-buildschedule. **Test cases**: [tc-plan-003](test-cases/tc-plan-003.md)\n"
    },
    "domain_model": {
     "path": "OrgDocument/orgModel/01/04/domain-model.md",
     "text": "<!-- Identifier: D-04 -->\n\n# 04 - Planning Boundary — Domain Model\n\n**Hierarchy Level**: 1\n\nRequirementsSet and TaskBreakdown are organization master data, defined in [the organization's domain model](../../domain-model.md) and referenced here by name. Model 01 had no content for this stage before PRJ-10.\n\n## Domain Class Diagram\n\n```mermaid\nclassDiagram\n    class RequirementsSet:::entity\n    class TaskBreakdown:::entity\n    class EffortEstimate:::entity {\n        +taskEstimates: list\n        +totalExpectedDays: float\n        +confidenceInterval: string\n        +historicalDataUsed: bool\n    }\n    class ProjectSchedule:::entity {\n        +startDate: date\n        +criticalPath: list\n        +buffer: float\n        +milestones: list\n        +calendarCommitted: bool\n    }\n    EffortEstimate --> TaskBreakdown : estimates\n    ProjectSchedule --> TaskBreakdown : schedules\n    ProjectSchedule --> EffortEstimate : uses\n\n    classDef actor fill:#e1f5fe\n    classDef entity fill:#f3e5f5\n    classDef enum fill:#fff3e0\n    classDef ai fill:#e8f5e8\n```\n\n## Entities\n\n| Class | What it is | Defined | Owner |\n|---|---|---|---|\n| EffortEstimate | Task and project estimates | here | EffortEstimation |\n| ProjectSchedule | Schedule, critical path and milestones | here | ScheduleBuilding |\n\n## Relationships to Other Models\n\n- TaskBreakdown **traces to** RequirementsSet ([the organization's domain model](../../domain-model.md)).\n- EffortEstimate **estimates** TaskBreakdown ([the organization's domain model](../../domain-model.md)).\n- [01](../01/main.md)'s task files are generated from TaskBreakdown, and its project plan is written from all three.\n\n## Business Rules\n\n1. Every in-scope requirement is covered by at least one task.\n2. Every acceptance criterion is testable.\n3. Estimates made without historical data are labelled as such and given a wider interval.\n4. Every date follows from a stated start date, or the calendar is marked uncommitted.\n"
    }
   }
  },
  "processes": [],
  "shared": [
   "RequirementsSet",
   "TaskBreakdown"
  ],
  "warnings": []
 }
};
