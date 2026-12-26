/* Model navigation level data for 01/08: its map and scene data. Written by the build. */
((window.ModelNavigation = window.ModelNavigation || {}).levels = window.ModelNavigation.levels || {})["01/08"] = {
 "folder": "01/08",
 "map": {
  "format": "org-model-map-level",
  "format_version": "3.0",
  "folder": "01/08",
  "model": {
   "id": "edps-skill-development-process/OrchestrationMeta",
   "name": "Orchestration and Meta Boundary",
   "process": "edps-skill-development-process",
   "level": 2,
   "parent": "edps-skill-development-process",
   "children": [],
   "boundary": "edps-skill-development-process#EDPS Skill Development",
   "diagram": "OrgDocument/orgModel/01/08/collaboration.md",
   "domain_model": "OrgDocument/orgModel/01/08/domain-model.md",
   "boundaries": [
    "edps-skill-development-process/OrchestrationMeta#Orchestration and Meta"
   ],
   "entities": [
    "edps-skill-development-process/SkillRegistry",
    "edps-skill-development-process/ProjectState",
    "edps-skill-development-process/ProjectRecord",
    "edps-skill-development-process/AIAgentSkill"
   ],
   "placeholders": [],
   "linked_models": [
    "01",
    "01/01",
    "01/07"
   ],
   "child_boundaries": {}
  },
  "boundaries": [
   {
    "id": "edps-skill-development-process/OrchestrationMeta#Orchestration and Meta",
    "model": "edps-skill-development-process/OrchestrationMeta",
    "label": "Orchestration and Meta",
    "color": null,
    "entities": [
     "edps-skill-development-process/SkillRegistry",
     "edps-skill-development-process/ProjectState",
     "edps-skill-development-process/ProjectRecord",
     "edps-skill-development-process/AIAgentSkill"
    ],
    "participant_count": 5
   }
  ],
  "entities": [
   {
    "id": "edps-skill-development-process/SkillRegistry",
    "model": "edps-skill-development-process/OrchestrationMeta",
    "boundary": "edps-skill-development-process/OrchestrationMeta#Orchestration and Meta",
    "name": "Skill Registry",
    "participant": "SkillRegistry",
    "class": "SkillRegistry",
    "class_source": "OrgDocument/orgModel/01/08/domain-model.md",
    "properties": [
     {
      "name": "path",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "categories",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "skills",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "SkillCreation",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/ProjectState",
    "model": "edps-skill-development-process/OrchestrationMeta",
    "boundary": "edps-skill-development-process/OrchestrationMeta#Orchestration and Meta",
    "name": "Project State",
    "participant": "ProjectState",
    "class": "ProjectState",
    "class_source": "OrgDocument/orgModel/01/08/domain-model.md",
    "properties": [
     {
      "name": "workflowArchetype",
      "type": "WorkflowArchetype",
      "visibility": "public",
      "description": null
     },
     {
      "name": "completedSkills",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "nextSkill",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "savedAt",
      "type": "datetime",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "WorkflowOrchestration",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/ProjectRecord",
    "model": "edps-skill-development-process/OrchestrationMeta",
    "boundary": "edps-skill-development-process/OrchestrationMeta#Orchestration and Meta",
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
    "id": "edps-skill-development-process/AIAgentSkill",
    "model": "edps-skill-development-process/OrchestrationMeta",
    "boundary": "edps-skill-development-process/OrchestrationMeta#Orchestration and Meta",
    "name": "AI Agent Skill",
    "participant": "AIAgentSkill",
    "class": "AIAgentSkill",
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
    "id": "edps-skill-development-process/IntegrationTestReport",
    "model": "edps-skill-development-process/ComplianceValidation",
    "name": "Integration Test Report",
    "class": "IntegrationTestReport"
   },
   {
    "id": "edps-skill-development-process/RequirementsSet",
    "model": "edps-skill-development-process",
    "name": "Requirements Set",
    "class": "RequirementsSet"
   },
   {
    "id": "edps-skill-development-process/StatusReport",
    "model": "edps-skill-development-process/ProjectTracking",
    "name": "Status Report",
    "class": "StatusReport"
   },
   {
    "id": "edps-skill-development-process/TaskBreakdown",
    "model": "edps-skill-development-process",
    "name": "Task Breakdown",
    "class": "TaskBreakdown"
   },
   {
    "id": "edps-skill-development-process/TaskFile",
    "model": "edps-skill-development-process/ProjectTracking",
    "name": "Task File",
    "class": "TaskFile"
   }
  ],
  "relationships": [
   {
    "id": "edps-skill-development-process/ComplianceValidation:CheckReport->AIAgentSkill:1",
    "model": "edps-skill-development-process/ComplianceValidation",
    "kind": "association",
    "label": "checks",
    "source_class": "CheckReport",
    "target_class": "AIAgentSkill",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": null,
    "target_entity": "edps-skill-development-process/AIAgentSkill",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/ComplianceValidation:IntegrationTestReport->AIAgentSkill:1",
    "model": "edps-skill-development-process/ComplianceValidation",
    "kind": "association",
    "label": "checks",
    "source_class": "IntegrationTestReport",
    "target_class": "AIAgentSkill",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/IntegrationTestReport",
    "target_entity": "edps-skill-development-process/AIAgentSkill",
    "cross_boundary": true,
    "cross_model": true
   },
   {
    "id": "edps-skill-development-process/OrchestrationMeta:ProjectState->AIAgentSkill:1",
    "model": "edps-skill-development-process/OrchestrationMeta",
    "kind": "association",
    "label": "next to run",
    "source_class": "ProjectState",
    "target_class": "AIAgentSkill",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/ProjectState",
    "target_entity": "edps-skill-development-process/AIAgentSkill",
    "cross_boundary": false,
    "cross_model": false
   },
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
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/OrchestrationMeta:ProjectState->WorkflowArchetype:1",
    "model": "edps-skill-development-process/OrchestrationMeta",
    "kind": "association",
    "label": "follows",
    "source_class": "ProjectState",
    "target_class": "WorkflowArchetype",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/ProjectState",
    "target_entity": null,
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/OrchestrationMeta:SkillRegistry->AIAgentSkill:1",
    "model": "edps-skill-development-process/OrchestrationMeta",
    "kind": "association",
    "label": "lists",
    "source_class": "SkillRegistry",
    "target_class": "AIAgentSkill",
    "source_cardinality": "1",
    "target_cardinality": "1..*",
    "source_entity": "edps-skill-development-process/SkillRegistry",
    "target_entity": "edps-skill-development-process/AIAgentSkill",
    "cross_boundary": false,
    "cross_model": false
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
    "cross_boundary": true,
    "cross_model": true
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
    "cross_boundary": true,
    "cross_model": true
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
    "id": "organisation:AIAgentSkill->SkillCategory:1@edps-skill-development-process",
    "model": "organisation",
    "kind": "association",
    "label": "belongs to",
    "source_class": "AIAgentSkill",
    "target_class": "SkillCategory",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/AIAgentSkill",
    "target_entity": null,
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
    "cross_boundary": false,
    "cross_model": false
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
    "cross_boundary": true,
    "cross_model": true
   }
  ],
  "placeholders": [],
  "classes": [
   {
    "class": "ProjectState",
    "properties": [
     {
      "name": "workflowArchetype",
      "type": "WorkflowArchetype",
      "visibility": "public",
      "description": null
     },
     {
      "name": "completedSkills",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "nextSkill",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "savedAt",
      "type": "datetime",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "SkillRegistry",
    "properties": [
     {
      "name": "path",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "categories",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "skills",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "WorkflowArchetype",
    "properties": [
     {
      "name": "STANDARD",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "RAPID",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "COMPLIANCE",
      "type": null,
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   }
  ],
  "class_homes": [
   {
    "class": "CheckReport",
    "process": "edps-skill-development-process",
    "model": "edps-skill-development-process/ComplianceValidation"
   },
   {
    "class": "SkillCategory",
    "process": "edps-skill-development-process",
    "model": "organisation"
   },
   {
    "class": "WorkflowArchetype",
    "process": "edps-skill-development-process",
    "model": "edps-skill-development-process/OrchestrationMeta"
   }
  ],
  "warnings": []
 },
 "scene": {
  "format": "process-navigator-level",
  "format_version": "2.0",
  "folder": "01/08",
  "scene": {
   "id": "01/08",
   "name": "Orchestration and Meta Boundary",
   "process": "01",
   "level": 2,
   "path": "OrgDocument/orgModel/01/08/collaboration.md",
   "parent": {
    "scene": "01",
    "participant": "OrchestrationMeta"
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
     "id": "OrchestrationMeta",
     "label": "Orchestration and Meta",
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
     "box": "Orchestration and Meta",
     "sub_scene": null,
     "figure": "boundary",
     "class": null
    },
    {
     "id": "SkillNavigation",
     "label": "Skill Navigation",
     "type": "control",
     "box": "Orchestration and Meta",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "WorkflowOrchestration",
     "label": "Workflow Orchestration",
     "type": "control",
     "box": "Orchestration and Meta",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "SkillCreation",
     "label": "Skill Creation",
     "type": "control",
     "box": "Orchestration and Meta",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "SkillRegistry",
     "label": "Skill Registry",
     "type": "entity",
     "box": "Orchestration and Meta",
     "sub_scene": null,
     "figure": "entity",
     "class": "SkillRegistry"
    },
    {
     "id": "ProjectRecord",
     "label": "Project Record",
     "type": "entity",
     "box": "Orchestration and Meta",
     "sub_scene": null,
     "figure": "entity",
     "class": "ProjectRecord"
    },
    {
     "id": "ProjectState",
     "label": "Project State",
     "type": "entity",
     "box": "Orchestration and Meta",
     "sub_scene": null,
     "figure": "entity",
     "class": "ProjectState"
    },
    {
     "id": "AIAgentSkill",
     "label": "AI Agent Skill",
     "type": "entity",
     "box": "Orchestration and Meta",
     "sub_scene": null,
     "figure": "entity",
     "class": "AIAgentSkill"
    }
   ],
   "boxes": [
    {
     "label": "Orchestration and Meta",
     "participants": [
      "AIAssistant",
      "SkillNavigation",
      "WorkflowOrchestration",
      "SkillCreation",
      "SkillRegistry",
      "ProjectRecord",
      "ProjectState",
      "AIAgentSkill"
     ]
    }
   ],
   "steps": [
    {
     "from": "Developer",
     "to": "OrchestrationMeta",
     "text": "Ask what to do next",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 0,
     "items": []
    },
    {
     "from": "OrchestrationMeta",
     "to": "AIAssistant",
     "text": "Ask what to do next",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 1,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "SkillNavigation",
     "text": "Recommend skills",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 2,
     "items": []
    },
    {
     "from": "SkillNavigation",
     "to": "SkillRegistry",
     "text": "Read the catalogue",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 3,
     "items": [
      {
       "entity": "SkillRegistry",
       "class": "SkillRegistry",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "SkillNavigation",
     "to": "ProjectRecord",
     "text": "Read the project's outputs",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 4,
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
     "from": "AIAssistant",
     "to": "OrchestrationMeta",
     "text": "Recommended sequence and next step",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 5,
     "items": []
    },
    {
     "from": "OrchestrationMeta",
     "to": "Developer",
     "text": "Recommended sequence and next step",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 6,
     "items": []
    },
    {
     "from": "Developer",
     "to": "OrchestrationMeta",
     "text": "Run the workflow",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 7,
     "items": []
    },
    {
     "from": "OrchestrationMeta",
     "to": "AIAssistant",
     "text": "Run the workflow",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 8,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "WorkflowOrchestration",
     "text": "Run the archetype's skills",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 9,
     "items": []
    },
    {
     "from": "WorkflowOrchestration",
     "to": "AIAgentSkill",
     "text": "Run the skill and its gate",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 10,
     "items": [
      {
       "entity": "AIAgentSkill",
       "class": "AIAgentSkill",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "WorkflowOrchestration",
     "to": "ProjectState",
     "text": "Save progress",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 11,
     "items": [
      {
       "entity": "ProjectState",
       "class": "ProjectState",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "Developer",
     "to": "OrchestrationMeta",
     "text": "Create the skill",
     "arrow": "->>",
     "kind": "request",
     "block": "b2",
     "branch": 0,
     "n": 12,
     "items": []
    },
    {
     "from": "OrchestrationMeta",
     "to": "AIAssistant",
     "text": "Create the skill",
     "arrow": "->>",
     "kind": "request",
     "block": "b2",
     "branch": 0,
     "n": 13,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "SkillCreation",
     "text": "Write the skill",
     "arrow": "->>",
     "kind": "request",
     "block": "b2",
     "branch": 0,
     "n": 14,
     "items": []
    },
    {
     "from": "SkillCreation",
     "to": "AIAgentSkill",
     "text": "Write SKILL.md, scripts and gate",
     "arrow": "->>",
     "kind": "request",
     "block": "b2",
     "branch": 0,
     "n": 15,
     "items": [
      {
       "entity": "AIAgentSkill",
       "class": "AIAgentSkill",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "SkillCreation",
     "to": "SkillRegistry",
     "text": "Add it to the catalogue",
     "arrow": "->>",
     "kind": "request",
     "block": "b2",
     "branch": 0,
     "n": 16,
     "items": [
      {
       "entity": "SkillRegistry",
       "class": "SkillRegistry",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "OrchestrationMeta",
     "text": "Workflow done, or stopped at a gate",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 17,
     "items": [
      {
       "entity": "AIAgentSkill",
       "class": "AIAgentSkill",
       "role": "carry",
       "written_at": 15
      },
      {
       "entity": "SkillRegistry",
       "class": "SkillRegistry",
       "role": "carry",
       "written_at": 16
      }
     ]
    },
    {
     "from": "OrchestrationMeta",
     "to": "Developer",
     "text": "Workflow done, or stopped at a gate",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 18,
     "items": [
      {
       "entity": "AIAgentSkill",
       "class": "AIAgentSkill",
       "role": "carry",
       "written_at": 15
      },
      {
       "entity": "SkillRegistry",
       "class": "SkillRegistry",
       "role": "carry",
       "written_at": 16
      }
     ]
    }
   ],
   "blocks": [
    {
     "id": "b1",
     "kind": "loop",
     "parent": null,
     "parent_branch": null,
     "branches": [
      {
       "label": "Each skill in the workflow",
       "first": 10,
       "last": 11
      }
     ]
    },
    {
     "id": "b2",
     "kind": "opt",
     "parent": null,
     "parent_branch": null,
     "branches": [
      {
       "label": "A new or changed skill is needed",
       "first": 12,
       "last": 16
      }
     ]
    }
   ],
   "documents": {
    "flow": {
     "path": "OrgDocument/orgModel/01/08/process.md",
     "text": "<!-- Identifier: P-08 -->\n\n# 08 - Orchestration and Meta Boundary — Process Flow\n\n**Hierarchy Level**: 1\n\n```mermaid\nflowchart TD\n    A[Request from the Developer] --> S1[1. Recommend skills]\n    S1 --> S2[2. Run the workflow]\n    S2 --> Q1{Gate passes?}\n    Q1 -->|No| F[Stop and report the gate]\n    Q1 -->|Yes| Q2{More skills?}\n    Q2 -->|Yes| S2\n    Q2 -->|No| Q3{Skill missing or wrong?}\n    Q3 -->|Yes| S3[3. Create or change the skill]\n    S3 --> S1\n    Q3 -->|No| Z[Done]\n```\n\n## Process Description\n\n### 1. Recommend skills\nMatch the request and the project's state to skills, and say what to run next and why.\n\n**Skill**: edps-skill-navigator. **Test cases**: [tc-nav-001](test-cases/tc-nav-001.md)\n\n### 2. Run the workflow\nRun the chosen archetype's skills in order, check each gate, and save progress so the workflow can resume.\n\n**Skill**: edps-workflow-orchestrator. **Test cases**: [tc-orch-001](test-cases/tc-orch-001.md), [tc-orch-002](test-cases/tc-orch-002.md)\n\n### 3. Create or change a skill\nWrite a new skill's SKILL.md, scripts and gate, and add it to the catalogue.\n\n**Skill**: skill-creator. **Test cases**: [tc-skill-001](test-cases/tc-skill-001.md)\n"
    },
    "domain_model": {
     "path": "OrgDocument/orgModel/01/08/domain-model.md",
     "text": "<!-- Identifier: D-08 -->\n\n# 08 - Orchestration and Meta Boundary — Domain Model\n\n**Hierarchy Level**: 1\n\nProjectRecord and AIAgentSkill are organization master data, defined in [the organization's domain model](../../domain-model.md) and referenced here by name. SkillRegistry and ProjectState replace model 01's Skill Registry and Project Context participants, which had no class; model 01's SkillNavigator and SkillCreator skill classes are dropped (DD-002).\n\n## Domain Class Diagram\n\n```mermaid\nclassDiagram\n    class SkillRegistry:::entity {\n        +path: path\n        +categories: list\n        +skills: list\n    }\n    class ProjectRecord:::entity\n    class ProjectState:::entity {\n        +workflowArchetype: WorkflowArchetype\n        +completedSkills: list\n        +nextSkill: string\n        +savedAt: datetime\n    }\n    class AIAgentSkill:::ai\n    class WorkflowArchetype:::enum {\n        <<enumeration>>\n        STANDARD\n        RAPID\n        COMPLIANCE\n    }\n    SkillRegistry \"1\" --> \"1..*\" AIAgentSkill : lists\n    ProjectState --> ProjectRecord : progress of\n    ProjectState --> AIAgentSkill : next to run\n    ProjectState --> WorkflowArchetype : follows\n\n    classDef actor fill:#e1f5fe\n    classDef entity fill:#f3e5f5\n    classDef enum fill:#fff3e0\n    classDef ai fill:#e8f5e8\n```\n\n## Entities\n\n| Class | What it is | Defined | Owner |\n|---|---|---|---|\n| SkillRegistry | The skill catalogue | here | SkillCreation |\n| ProjectState | A workflow's saved progress | here | WorkflowOrchestration |\n| WorkflowArchetype | Standard, rapid or compliance workflow | here | WorkflowOrchestration |\n\n## Lifecycles\n\n### Without a lifecycle\n\n| Class | Reason |\n|---|---|\n| ProjectState | Workflow progress: a process's state, not a business entity's |\n| SkillRegistry | A catalogue that only grows as skills are added |\n\n## Relationships to Other Models\n\n- SkillRegistry **lists** AIAgentSkill ([the organization's domain model](../../domain-model.md)).\n- ProjectState **records the progress of** ProjectRecord ([the organization's domain model](../../domain-model.md)).\n\n## Business Rules\n\n1. A workflow stops at the first gate that fails.\n2. Every skill has a completion gate and is listed in the catalogue.\n3. A resumed workflow never re-runs a completed skill.\n4. Recommendations say why, citing what the project already has.\n"
    }
   }
  },
  "processes": [],
  "shared": [
   "AIAgentSkill",
   "ProjectRecord"
  ],
  "warnings": []
 }
};
