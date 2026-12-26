/* Model navigation level data for 01/05/02: its map and scene data. Written by the build. */
((window.ModelNavigation = window.ModelNavigation || {}).levels = window.ModelNavigation.levels || {})["01/05/02"] = {
 "folder": "01/05/02",
 "map": {
  "format": "org-model-map-level",
  "format_version": "3.0",
  "folder": "01/05/02",
  "model": {
   "id": "edps-skill-development-process/UseCaseUIModeling",
   "name": "Use-Case and UI Models Boundary",
   "process": "edps-skill-development-process",
   "level": 3,
   "parent": "edps-skill-development-process/DesignVisualization",
   "children": [],
   "boundary": "edps-skill-development-process/DesignVisualization#Design and Visualization",
   "diagram": "OrgDocument/orgModel/01/05/02/collaboration.md",
   "domain_model": "OrgDocument/orgModel/01/05/02/domain-model.md",
   "boundaries": [
    "edps-skill-development-process/UseCaseUIModeling#Use-Case and UI Modeling"
   ],
   "entities": [
    "edps-skill-development-process/UseCaseModel",
    "edps-skill-development-process/UseCaseScript",
    "edps-skill-development-process/AlignmentReport",
    "edps-skill-development-process/ModelFolder",
    "edps-skill-development-process/RequirementsSet",
    "edps-skill-development-process/UIModel"
   ],
   "placeholders": [],
   "linked_models": [
    "01",
    "01/02",
    "01/05/01",
    "01/05/03"
   ],
   "child_boundaries": {}
  },
  "boundaries": [
   {
    "id": "edps-skill-development-process/UseCaseUIModeling#Use-Case and UI Modeling",
    "model": "edps-skill-development-process/UseCaseUIModeling",
    "label": "Use-Case and UI Modeling",
    "color": null,
    "entities": [
     "edps-skill-development-process/UseCaseModel",
     "edps-skill-development-process/UseCaseScript",
     "edps-skill-development-process/AlignmentReport",
     "edps-skill-development-process/ModelFolder",
     "edps-skill-development-process/RequirementsSet",
     "edps-skill-development-process/UIModel"
    ],
    "participant_count": 6
   }
  ],
  "entities": [
   {
    "id": "edps-skill-development-process/UseCaseModel",
    "model": "edps-skill-development-process/UseCaseUIModeling",
    "boundary": "edps-skill-development-process/UseCaseUIModeling#Use-Case and UI Modeling",
    "name": "Use-Case Model",
    "participant": "UseCaseModel",
    "class": "UseCaseModel",
    "class_source": "OrgDocument/orgModel/01/05/02/domain-model.md",
    "properties": [
     {
      "name": "boundaryId",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "actors",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "useCases",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "UseCaseModeling",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/UseCaseScript",
    "model": "edps-skill-development-process/UseCaseUIModeling",
    "boundary": "edps-skill-development-process/UseCaseUIModeling#Use-Case and UI Modeling",
    "name": "Use-Case Script",
    "participant": "UseCaseScript",
    "class": "UseCaseScript",
    "class_source": "OrgDocument/orgModel/01/05/02/domain-model.md",
    "properties": [
     {
      "name": "useCaseId",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "mainFlow",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "alternateFlows",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "requirementRefs",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "UseCaseModeling",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/AlignmentReport",
    "model": "edps-skill-development-process/UseCaseUIModeling",
    "boundary": "edps-skill-development-process/UseCaseUIModeling#Use-Case and UI Modeling",
    "name": "Alignment Report",
    "participant": "AlignmentReport",
    "class": "AlignmentReport",
    "class_source": "OrgDocument/orgModel/01/05/02/domain-model.md",
    "properties": [
     {
      "name": "scope",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "passed",
      "type": "bool",
      "visibility": "public",
      "description": null
     },
     {
      "name": "mismatches",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "AlignmentValidation",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/ModelFolder",
    "model": "edps-skill-development-process/UseCaseUIModeling",
    "boundary": "edps-skill-development-process/UseCaseUIModeling#Use-Case and UI Modeling",
    "name": "Model Folder",
    "participant": "ModelFolder",
    "class": "ModelFolder",
    "class_source": "OrgDocument/orgModel/01/05/domain-model.md",
    "properties": [],
    "operations": [],
    "owner": "ProcessModeling",
    "placed_under": null,
    "home": "01/05"
   },
   {
    "id": "edps-skill-development-process/RequirementsSet",
    "model": "edps-skill-development-process/UseCaseUIModeling",
    "boundary": "edps-skill-development-process/UseCaseUIModeling#Use-Case and UI Modeling",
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
    "id": "edps-skill-development-process/UIModel",
    "model": "edps-skill-development-process/UseCaseUIModeling",
    "boundary": "edps-skill-development-process/UseCaseUIModeling#Use-Case and UI Modeling",
    "name": "UI Model",
    "participant": "UIModel",
    "class": "UIModel",
    "class_source": "OrgDocument/orgModel/01/05/domain-model.md",
    "properties": [],
    "operations": [],
    "owner": "UseCaseUIModeling",
    "placed_under": null,
    "home": "01/05"
   }
  ],
  "far_entities": [
   {
    "id": "edps-skill-development-process/CollaborationDiagram",
    "model": "edps-skill-development-process/ProcessModeling",
    "name": "Collaboration Diagram",
    "class": "CollaborationDiagram"
   },
   {
    "id": "edps-skill-development-process/DomainConcepts",
    "model": "edps-skill-development-process",
    "name": "Domain Concepts",
    "class": "DomainConcepts"
   },
   {
    "id": "edps-skill-development-process/MigrationReport",
    "model": "edps-skill-development-process/ProcessModeling",
    "name": "Migration Report",
    "class": "MigrationReport"
   },
   {
    "id": "edps-skill-development-process/OrgModel",
    "model": "edps-skill-development-process",
    "name": "Org Model",
    "class": "OrgModel"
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
    "id": "edps-skill-development-process/ScreenInventory",
    "model": "edps-skill-development-process/UIPrototyping",
    "name": "Screen Inventory",
    "class": "ScreenInventory"
   },
   {
    "id": "edps-skill-development-process/TaskBreakdown",
    "model": "edps-skill-development-process",
    "name": "Task Breakdown",
    "class": "TaskBreakdown"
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
    "id": "edps-skill-development-process/DesignVisualization:AlignmentReport->ModelFolder:1",
    "model": "edps-skill-development-process/DesignVisualization",
    "kind": "association",
    "label": "checks",
    "source_class": "AlignmentReport",
    "target_class": "ModelFolder",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/AlignmentReport",
    "target_entity": "edps-skill-development-process/ModelFolder",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/DesignVisualization:MigrationReport->ModelFolder:1",
    "model": "edps-skill-development-process/DesignVisualization",
    "kind": "association",
    "label": "renames",
    "source_class": "MigrationReport",
    "target_class": "ModelFolder",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/MigrationReport",
    "target_entity": "edps-skill-development-process/ModelFolder",
    "cross_boundary": true,
    "cross_model": true
   },
   {
    "id": "edps-skill-development-process/DesignVisualization:ModelFolder->CollaborationDiagram:1",
    "model": "edps-skill-development-process/DesignVisualization",
    "kind": "composition",
    "label": "holds",
    "source_class": "ModelFolder",
    "target_class": "CollaborationDiagram",
    "source_cardinality": "1",
    "target_cardinality": "1",
    "source_entity": "edps-skill-development-process/ModelFolder",
    "target_entity": "edps-skill-development-process/CollaborationDiagram",
    "cross_boundary": true,
    "cross_model": true
   },
   {
    "id": "edps-skill-development-process/DesignVisualization:ModelFolder->ModelFolder:1",
    "model": "edps-skill-development-process/DesignVisualization",
    "kind": "composition",
    "label": "sub-models",
    "source_class": "ModelFolder",
    "target_class": "ModelFolder",
    "source_cardinality": "1",
    "target_cardinality": "0..*",
    "source_entity": "edps-skill-development-process/ModelFolder",
    "target_entity": "edps-skill-development-process/ModelFolder",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/DesignVisualization:ModelFolder->UIModel:1",
    "model": "edps-skill-development-process/DesignVisualization",
    "kind": "composition",
    "label": "holds, software only",
    "source_class": "ModelFolder",
    "target_class": "UIModel",
    "source_cardinality": "1",
    "target_cardinality": "0..1",
    "source_entity": "edps-skill-development-process/ModelFolder",
    "target_entity": "edps-skill-development-process/UIModel",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/DesignVisualization:ModelFolder->UseCaseModel:1",
    "model": "edps-skill-development-process/DesignVisualization",
    "kind": "composition",
    "label": "holds",
    "source_class": "ModelFolder",
    "target_class": "UseCaseModel",
    "source_cardinality": "1",
    "target_cardinality": "0..1",
    "source_entity": "edps-skill-development-process/ModelFolder",
    "target_entity": "edps-skill-development-process/UseCaseModel",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/DesignVisualization:OrgModel->ModelFolder:1",
    "model": "edps-skill-development-process/DesignVisualization",
    "kind": "composition",
    "label": "folders",
    "source_class": "OrgModel",
    "target_class": "ModelFolder",
    "source_cardinality": "1",
    "target_cardinality": "1..*",
    "source_entity": "edps-skill-development-process/OrgModel",
    "target_entity": "edps-skill-development-process/ModelFolder",
    "cross_boundary": true,
    "cross_model": true
   },
   {
    "id": "edps-skill-development-process/DesignVisualization:ProcessNode->ModelFolder:1",
    "model": "edps-skill-development-process/DesignVisualization",
    "kind": "association",
    "label": "decomposed into",
    "source_class": "ProcessNode",
    "target_class": "ModelFolder",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": null,
    "target_entity": "edps-skill-development-process/ModelFolder",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/DesignVisualization:ScreenInventory->UIModel:1",
    "model": "edps-skill-development-process/DesignVisualization",
    "kind": "association",
    "label": "derived from",
    "source_class": "ScreenInventory",
    "target_class": "UIModel",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/ScreenInventory",
    "target_entity": "edps-skill-development-process/UIModel",
    "cross_boundary": true,
    "cross_model": true
   },
   {
    "id": "edps-skill-development-process/DesignVisualization:UIModel->UIModelEntry:1",
    "model": "edps-skill-development-process/DesignVisualization",
    "kind": "composition",
    "label": "entries",
    "source_class": "UIModel",
    "target_class": "UIModelEntry",
    "source_cardinality": "1",
    "target_cardinality": "1..*",
    "source_entity": "edps-skill-development-process/UIModel",
    "target_entity": null,
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/DesignVisualization:UIPrototype->UIModel:1",
    "model": "edps-skill-development-process/DesignVisualization",
    "kind": "association",
    "label": "prototypes",
    "source_class": "UIPrototype",
    "target_class": "UIModel",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": null,
    "target_entity": "edps-skill-development-process/UIModel",
    "cross_boundary": false,
    "cross_model": false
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
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/UseCaseUIModeling:UseCaseModel->UseCaseScript:1",
    "model": "edps-skill-development-process/UseCaseUIModeling",
    "kind": "composition",
    "label": "one per use case",
    "source_class": "UseCaseModel",
    "target_class": "UseCaseScript",
    "source_cardinality": "1",
    "target_cardinality": "1..*",
    "source_entity": "edps-skill-development-process/UseCaseModel",
    "target_entity": "edps-skill-development-process/UseCaseScript",
    "cross_boundary": false,
    "cross_model": false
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
    "class": "AlignmentReport",
    "properties": [
     {
      "name": "scope",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "passed",
      "type": "bool",
      "visibility": "public",
      "description": null
     },
     {
      "name": "mismatches",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "UseCaseModel",
    "properties": [
     {
      "name": "boundaryId",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "actors",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "useCases",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "UseCaseScript",
    "properties": [
     {
      "name": "useCaseId",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "mainFlow",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "alternateFlows",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "requirementRefs",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   }
  ],
  "class_homes": [
   {
    "class": "ProcessNode",
    "process": "edps-skill-development-process",
    "model": "edps-skill-development-process/ProcessModeling"
   },
   {
    "class": "Requirement",
    "process": "edps-skill-development-process",
    "model": "edps-skill-development-process/RequirementsProcessing"
   },
   {
    "class": "UIPrototype",
    "process": "edps-skill-development-process",
    "model": "edps-skill-development-process/UIPrototyping"
   }
  ],
  "warnings": []
 },
 "scene": {
  "format": "process-navigator-level",
  "format_version": "2.0",
  "folder": "01/05/02",
  "scene": {
   "id": "01/05/02",
   "name": "Use-Case and UI Models Boundary",
   "process": "01",
   "level": 3,
   "path": "OrgDocument/orgModel/01/05/02/collaboration.md",
   "parent": {
    "scene": "01/05",
    "participant": "UseCaseUIModeling"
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
     "id": "UseCaseUIModeling",
     "label": "Use-Case and UI Models",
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
     "box": "Use-Case and UI Modeling",
     "sub_scene": null,
     "figure": "boundary",
     "class": null
    },
    {
     "id": "UseCaseModeling",
     "label": "Use-Case Modeling",
     "type": "control",
     "box": "Use-Case and UI Modeling",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "UIModeling",
     "label": "UI Modeling",
     "type": "control",
     "box": "Use-Case and UI Modeling",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "AlignmentValidation",
     "label": "Alignment Validation",
     "type": "control",
     "box": "Use-Case and UI Modeling",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "ModelFolder",
     "label": "Model Folder",
     "type": "entity",
     "box": "Use-Case and UI Modeling",
     "sub_scene": null,
     "figure": "entity",
     "class": "ModelFolder"
    },
    {
     "id": "RequirementsSet",
     "label": "Requirements Set",
     "type": "entity",
     "box": "Use-Case and UI Modeling",
     "sub_scene": null,
     "figure": "entity",
     "class": "RequirementsSet"
    },
    {
     "id": "UseCaseModel",
     "label": "Use-Case Model",
     "type": "entity",
     "box": "Use-Case and UI Modeling",
     "sub_scene": null,
     "figure": "entity",
     "class": "UseCaseModel"
    },
    {
     "id": "UseCaseScript",
     "label": "Use-Case Script",
     "type": "entity",
     "box": "Use-Case and UI Modeling",
     "sub_scene": null,
     "figure": "entity",
     "class": "UseCaseScript"
    },
    {
     "id": "UIModel",
     "label": "UI Model",
     "type": "entity",
     "box": "Use-Case and UI Modeling",
     "sub_scene": null,
     "figure": "entity",
     "class": "UIModel"
    },
    {
     "id": "AlignmentReport",
     "label": "Alignment Report",
     "type": "entity",
     "box": "Use-Case and UI Modeling",
     "sub_scene": null,
     "figure": "entity",
     "class": "AlignmentReport"
    }
   ],
   "boxes": [
    {
     "label": "Use-Case and UI Modeling",
     "participants": [
      "AIAssistant",
      "UseCaseModeling",
      "UIModeling",
      "AlignmentValidation",
      "ModelFolder",
      "RequirementsSet",
      "UseCaseModel",
      "UseCaseScript",
      "UIModel",
      "AlignmentReport"
     ]
    }
   ],
   "steps": [
    {
     "from": "Developer",
     "to": "UseCaseUIModeling",
     "text": "Model use cases and UI for a boundary",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 0,
     "items": []
    },
    {
     "from": "UseCaseUIModeling",
     "to": "AIAssistant",
     "text": "Model use cases and UI for a boundary",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 1,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "ModelFolder",
     "text": "Read the declared boundary type",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 2,
     "items": [
      {
       "entity": "ModelFolder",
       "class": "ModelFolder",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "UseCaseUIModeling",
     "text": "Declare software or non-software first",
     "arrow": "-->>",
     "kind": "reply",
     "block": "b1",
     "branch": 0,
     "n": 3,
     "items": []
    },
    {
     "from": "UseCaseUIModeling",
     "to": "Developer",
     "text": "Declare software or non-software first",
     "arrow": "-->>",
     "kind": "reply",
     "block": "b1",
     "branch": 0,
     "n": 4,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "UseCaseModeling",
     "text": "Generate the use-case model",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 1,
     "n": 5,
     "items": []
    },
    {
     "from": "UseCaseModeling",
     "to": "ModelFolder",
     "text": "Read domain model, process and collaboration",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 1,
     "n": 6,
     "items": [
      {
       "entity": "ModelFolder",
       "class": "ModelFolder",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "UseCaseModeling",
     "to": "RequirementsSet",
     "text": "Read the boundary's requirements",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 1,
     "n": 7,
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
     "from": "UseCaseModeling",
     "to": "UseCaseModel",
     "text": "Write actors and use cases",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 1,
     "n": 8,
     "items": [
      {
       "entity": "UseCaseModel",
       "class": "UseCaseModel",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "UseCaseModeling",
     "to": "UseCaseScript",
     "text": "Write one script per use case",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 1,
     "n": 9,
     "items": [
      {
       "entity": "UseCaseScript",
       "class": "UseCaseScript",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "UIModeling",
     "text": "Generate the UI model",
     "arrow": "->>",
     "kind": "request",
     "block": "b2",
     "branch": 0,
     "n": 10,
     "items": []
    },
    {
     "from": "UIModeling",
     "to": "UseCaseModel",
     "text": "Read the use cases",
     "arrow": "->>",
     "kind": "request",
     "block": "b2",
     "branch": 0,
     "n": 11,
     "items": [
      {
       "entity": "UseCaseModel",
       "class": "UseCaseModel",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "UIModeling",
     "to": "UIModel",
     "text": "Write entries and aggregations",
     "arrow": "->>",
     "kind": "request",
     "block": "b2",
     "branch": 0,
     "n": 12,
     "items": [
      {
       "entity": "UIModel",
       "class": "UIModel",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "AlignmentValidation",
     "text": "Check the models agree",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 1,
     "n": 13,
     "items": []
    },
    {
     "from": "AlignmentValidation",
     "to": "ModelFolder",
     "text": "Read the domain model",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 1,
     "n": 14,
     "items": [
      {
       "entity": "ModelFolder",
       "class": "ModelFolder",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "AlignmentValidation",
     "to": "AlignmentReport",
     "text": "Write the result",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 1,
     "n": 15,
     "items": [
      {
       "entity": "AlignmentReport",
       "class": "AlignmentReport",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "UseCaseUIModeling",
     "text": "Models aligned, or the mismatches",
     "arrow": "-->>",
     "kind": "reply",
     "block": "b1",
     "branch": 1,
     "n": 16,
     "items": [
      {
       "entity": "UseCaseModel",
       "class": "UseCaseModel",
       "role": "carry",
       "written_at": 8
      },
      {
       "entity": "UseCaseScript",
       "class": "UseCaseScript",
       "role": "carry",
       "written_at": 9
      },
      {
       "entity": "UIModel",
       "class": "UIModel",
       "role": "carry",
       "written_at": 12
      },
      {
       "entity": "AlignmentReport",
       "class": "AlignmentReport",
       "role": "carry",
       "written_at": 15
      }
     ]
    },
    {
     "from": "UseCaseUIModeling",
     "to": "Developer",
     "text": "Models aligned, or the mismatches",
     "arrow": "-->>",
     "kind": "reply",
     "block": "b1",
     "branch": 1,
     "n": 17,
     "items": [
      {
       "entity": "UseCaseModel",
       "class": "UseCaseModel",
       "role": "carry",
       "written_at": 8
      },
      {
       "entity": "UseCaseScript",
       "class": "UseCaseScript",
       "role": "carry",
       "written_at": 9
      },
      {
       "entity": "UIModel",
       "class": "UIModel",
       "role": "carry",
       "written_at": 12
      },
      {
       "entity": "AlignmentReport",
       "class": "AlignmentReport",
       "role": "carry",
       "written_at": 15
      }
     ]
    }
   ],
   "blocks": [
    {
     "id": "b1",
     "kind": "alt",
     "parent": null,
     "parent_branch": null,
     "branches": [
      {
       "label": "Boundary type unknown",
       "first": 3,
       "last": 4
      },
      {
       "label": "Type declared",
       "first": 5,
       "last": 17
      }
     ]
    },
    {
     "id": "b2",
     "kind": "opt",
     "parent": "b1",
     "parent_branch": 1,
     "branches": [
      {
       "label": "Software boundary",
       "first": 10,
       "last": 12
      }
     ]
    }
   ],
   "documents": {
    "flow": {
     "path": "OrgDocument/orgModel/01/05/02/process.md",
     "text": "<!-- Identifier: P-05-02 -->\n\n# 02 - Use-Case and UI Models Boundary — Process Flow\n\n**Hierarchy Level**: 2\n\n```mermaid\nflowchart TD\n    A[Boundary folder ready] --> S1[1. Check the boundary type]\n    S1 --> Q1{Declared?}\n    Q1 -->|unknown| X[Ask the Developer to declare it]\n    X --> S1\n    Q1 -->|Yes| S2[2. Generate the use-case model]\n    S2 --> Q2{Software boundary?}\n    Q2 -->|Yes| S3[3. Generate the UI model]\n    S3 --> S4\n    Q2 -->|No| S4[4. Validate alignment]\n    S4 --> Q3{Aligned?}\n    Q3 -->|No| S2\n    Q3 -->|Yes| Z[Ready for prototyping]\n```\n\n## Process Description\n\n### 1. Check the boundary type\nRead the `## System Boundary` section; a boundary marked `unknown` is refused until the Developer declares it.\n\n**Skill**: edps-usecase-generatemodel. **Test cases**: [tc-ucui-001](test-cases/tc-ucui-001.md)\n\n### 2. Generate the use-case model\nWrite the boundary's actors, use cases traced to requirements, and one script per use case.\n\n**Skill**: edps-usecase-generatemodel. **Test cases**: [tc-ucui-002](test-cases/tc-ucui-002.md)\n\n### 3. Generate the UI model\nFor a software boundary only: aggregate domain entities into UI model entries.\n\n**Skill**: edps-ui-generatemodel. **Test cases**: [tc-ucui-003](test-cases/tc-ucui-003.md), [tc-ucui-004](test-cases/tc-ucui-004.md)\n\n### 4. Validate alignment\nCheck that the domain, use-case and UI models refer to the same entities and boundaries, and write the report.\n\n**Skill**: edps-model-validatealignment. **Test cases**: [tc-ucui-005](test-cases/tc-ucui-005.md)\n"
    },
    "domain_model": {
     "path": "OrgDocument/orgModel/01/05/02/domain-model.md",
     "text": "<!-- Identifier: D-05-02 -->\n\n# 02 - Use-Case and UI Models Boundary — Domain Model\n\n**Hierarchy Level**: 2\n\nUseCaseModel, UseCaseScript and AlignmentReport are defined here. ModelFolder and UIModel are drawn here by name only; they are defined in [05](../domain-model.md). The UI model's entries and aggregations (UIModelEntry, Aggregation) are defined only in [process 02's domain model](../../../02/domain-model.md), which the skills read (DD-001), and are not drawn here. RequirementsSet is organization master data, defined in [the organization's domain model](../../../domain-model.md).\n\n## Domain Class Diagram\n\n```mermaid\nclassDiagram\n    class ModelFolder:::entity\n    class RequirementsSet:::entity\n    class UseCaseModel:::entity {\n        +boundaryId: string\n        +actors: list\n        +useCases: list\n    }\n    class UseCaseScript:::entity {\n        +useCaseId: string\n        +mainFlow: list\n        +alternateFlows: list\n        +requirementRefs: list\n    }\n    class UIModel:::entity\n    class AlignmentReport:::entity {\n        +scope: string\n        +passed: bool\n        +mismatches: list\n    }\n    UseCaseModel --> RequirementsSet : traces to\n    UseCaseModel \"1\" *-- \"1..*\" UseCaseScript : one per use case\n\n    classDef actor fill:#e1f5fe\n    classDef entity fill:#f3e5f5\n    classDef enum fill:#fff3e0\n    classDef ai fill:#e8f5e8\n```\n\n## Entities\n\n| Class | What it is | Defined | Owner |\n|---|---|---|---|\n| UseCaseModel | A boundary's actors and use cases | here | UseCaseModeling |\n| UseCaseScript | One use case's flows | here | UseCaseModeling |\n| AlignmentReport | The alignment check's result | here | AlignmentValidation |\n\n## Relationships to Other Models\n\n- ModelFolder **holds** UIModel, for a software boundary only ([05](../domain-model.md)).\n- UIModel **aggregates** DomainConcepts ([the organization's domain model](../../../domain-model.md)) through its entries.\n- ScreenInventory in [05/03](../03/domain-model.md) **is derived from** UIModel.\n- UseCaseModel **traces to** RequirementsSet ([the organization's domain model](../../../domain-model.md)).\n- ModelFolder **holds** UseCaseModel (stated in [05](../domain-model.md)).\n- AlignmentReport **checks** ModelFolder (stated in [05](../domain-model.md)).\n\n## Business Rules\n\n1. A boundary's type must be declared before any use-case or UI model is made.\n2. Only a software boundary gets a UI model.\n3. Every use case traces to at least one requirement.\n4. A UI model entry refers only to entities defined in its own boundary's domain model.\n5. Every modeling round ends with an alignment check.\n"
    }
   }
  },
  "processes": [],
  "shared": [
   "RequirementsSet"
  ],
  "warnings": []
 }
};
