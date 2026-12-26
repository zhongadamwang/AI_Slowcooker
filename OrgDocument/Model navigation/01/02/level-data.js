/* Model navigation level data for 01/02: its map and scene data. Written by the build. */
((window.ModelNavigation = window.ModelNavigation || {}).levels = window.ModelNavigation.levels || {})["01/02"] = {
 "folder": "01/02",
 "map": {
  "format": "org-model-map-level",
  "format_version": "3.0",
  "folder": "01/02",
  "model": {
   "id": "edps-skill-development-process/RequirementsProcessing",
   "name": "Requirements Processing Boundary",
   "process": "edps-skill-development-process",
   "level": 2,
   "parent": "edps-skill-development-process",
   "children": [],
   "boundary": "edps-skill-development-process#EDPS Skill Development",
   "diagram": "OrgDocument/orgModel/01/02/collaboration.md",
   "domain_model": "OrgDocument/orgModel/01/02/domain-model.md",
   "boundaries": [
    "edps-skill-development-process/RequirementsProcessing#Requirements Processing"
   ],
   "entities": [
    "edps-skill-development-process/SourceMaterial",
    "edps-skill-development-process/SanitizedRequirements",
    "edps-skill-development-process/W5HAnalysis",
    "edps-skill-development-process/ScopeAnalysis",
    "edps-skill-development-process/RequirementsSet"
   ],
   "placeholders": [],
   "linked_models": [
    "01",
    "01/05/02"
   ],
   "child_boundaries": {}
  },
  "boundaries": [
   {
    "id": "edps-skill-development-process/RequirementsProcessing#Requirements Processing",
    "model": "edps-skill-development-process/RequirementsProcessing",
    "label": "Requirements Processing",
    "color": null,
    "entities": [
     "edps-skill-development-process/SourceMaterial",
     "edps-skill-development-process/SanitizedRequirements",
     "edps-skill-development-process/W5HAnalysis",
     "edps-skill-development-process/ScopeAnalysis",
     "edps-skill-development-process/RequirementsSet"
    ],
    "participant_count": 10
   }
  ],
  "entities": [
   {
    "id": "edps-skill-development-process/SourceMaterial",
    "model": "edps-skill-development-process/RequirementsProcessing",
    "boundary": "edps-skill-development-process/RequirementsProcessing#Requirements Processing",
    "name": "Source Material",
    "participant": "SourceMaterial",
    "class": "SourceMaterial",
    "class_source": "OrgDocument/orgModel/01/02/domain-model.md",
    "properties": [
     {
      "name": "fileName",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "format",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "receivedOn",
      "type": "date",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "SourceMaterial",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/SanitizedRequirements",
    "model": "edps-skill-development-process/RequirementsProcessing",
    "boundary": "edps-skill-development-process/RequirementsProcessing#Requirements Processing",
    "name": "Sanitized Requirements",
    "participant": "SanitizedRequirements",
    "class": "SanitizedRequirements",
    "class_source": "OrgDocument/orgModel/01/02/domain-model.md",
    "properties": [
     {
      "name": "text",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "report",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "removedItems",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "Sanitize",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/W5HAnalysis",
    "model": "edps-skill-development-process/RequirementsProcessing",
    "boundary": "edps-skill-development-process/RequirementsProcessing#Requirements Processing",
    "name": "W5H Analysis",
    "participant": "W5HAnalysis",
    "class": "W5HAnalysis",
    "class_source": "OrgDocument/orgModel/01/02/domain-model.md",
    "properties": [
     {
      "name": "who",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "what",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "when",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "where",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "why",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "how",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "gaps",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "W5HAnalysisStep",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/ScopeAnalysis",
    "model": "edps-skill-development-process/RequirementsProcessing",
    "boundary": "edps-skill-development-process/RequirementsProcessing#Requirements Processing",
    "name": "Scope Analysis",
    "participant": "ScopeAnalysis",
    "class": "ScopeAnalysis",
    "class_source": "OrgDocument/orgModel/01/02/domain-model.md",
    "properties": [
     {
      "name": "features",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "mvpFeatures",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "deferred",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "ScopeMinimization",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/RequirementsSet",
    "model": "edps-skill-development-process/RequirementsProcessing",
    "boundary": "edps-skill-development-process/RequirementsProcessing#Requirements Processing",
    "name": "Requirements Set",
    "participant": "RequirementsSet",
    "class": "RequirementsSet",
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
    "id": "edps-skill-development-process/TaskBreakdown",
    "model": "edps-skill-development-process",
    "name": "Task Breakdown",
    "class": "TaskBreakdown"
   },
   {
    "id": "edps-skill-development-process/UseCaseModel",
    "model": "edps-skill-development-process/UseCaseUIModeling",
    "name": "Use-Case Model",
    "class": "UseCaseModel"
   }
  ],
  "relationships": [
   {
    "id": "edps-skill-development-process/RequirementsProcessing:Requirement->SourceMaterial:1",
    "model": "edps-skill-development-process/RequirementsProcessing",
    "kind": "association",
    "label": "traced to",
    "source_class": "Requirement",
    "target_class": "SourceMaterial",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": null,
    "target_entity": "edps-skill-development-process/SourceMaterial",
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
    "id": "edps-skill-development-process/RequirementsProcessing:SanitizedRequirements->SourceMaterial:1",
    "model": "edps-skill-development-process/RequirementsProcessing",
    "kind": "association",
    "label": "cleaned from",
    "source_class": "SanitizedRequirements",
    "target_class": "SourceMaterial",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/SanitizedRequirements",
    "target_entity": "edps-skill-development-process/SourceMaterial",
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
    "cross_boundary": false,
    "cross_model": false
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
    "cross_boundary": false,
    "cross_model": false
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
    "class": "Requirement",
    "properties": [
     {
      "name": "id",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "text",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "sourceFile",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "locationHint",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "tags",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "confidence",
      "type": "float",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "SanitizedRequirements",
    "properties": [
     {
      "name": "text",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "report",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "removedItems",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "ScopeAnalysis",
    "properties": [
     {
      "name": "features",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "mvpFeatures",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "deferred",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "SourceMaterial",
    "properties": [
     {
      "name": "fileName",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "format",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "receivedOn",
      "type": "date",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "W5HAnalysis",
    "properties": [
     {
      "name": "who",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "what",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "when",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "where",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "why",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "how",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "gaps",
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
  "folder": "01/02",
  "scene": {
   "id": "01/02",
   "name": "Requirements Processing Boundary",
   "process": "01",
   "level": 2,
   "path": "OrgDocument/orgModel/01/02/collaboration.md",
   "parent": {
    "scene": "01",
    "participant": "RequirementsProcessing"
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
     "id": "RequirementSource",
     "label": "Requirement Source",
     "type": "actor",
     "box": null,
     "sub_scene": null,
     "figure": "person",
     "class": null
    },
    {
     "id": "RequirementsProcessing",
     "label": "Requirements Processing",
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
     "box": "Requirements Processing",
     "sub_scene": null,
     "figure": "boundary",
     "class": null
    },
    {
     "id": "Sanitize",
     "label": "Requirements Sanitize",
     "type": "control",
     "box": "Requirements Processing",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "Ingest",
     "label": "Requirements Ingest",
     "type": "control",
     "box": "Requirements Processing",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "Merge",
     "label": "Requirements Merge",
     "type": "control",
     "box": "Requirements Processing",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "GoalsExtraction",
     "label": "Goals Extraction",
     "type": "control",
     "box": "Requirements Processing",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "W5HAnalysisStep",
     "label": "W5H Analysis Step",
     "type": "control",
     "box": "Requirements Processing",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "ScopeMinimization",
     "label": "Scope Minimization",
     "type": "control",
     "box": "Requirements Processing",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "SourceMaterial",
     "label": "Source Material",
     "type": "entity",
     "box": "Requirements Processing",
     "sub_scene": null,
     "figure": "entity",
     "class": "SourceMaterial"
    },
    {
     "id": "SanitizedRequirements",
     "label": "Sanitized Requirements",
     "type": "entity",
     "box": "Requirements Processing",
     "sub_scene": null,
     "figure": "entity",
     "class": "SanitizedRequirements"
    },
    {
     "id": "RequirementsSet",
     "label": "Requirements Set",
     "type": "entity",
     "box": "Requirements Processing",
     "sub_scene": null,
     "figure": "entity",
     "class": "RequirementsSet"
    },
    {
     "id": "W5HAnalysis",
     "label": "W5H Analysis",
     "type": "entity",
     "box": "Requirements Processing",
     "sub_scene": null,
     "figure": "entity",
     "class": "W5HAnalysis"
    },
    {
     "id": "ScopeAnalysis",
     "label": "Scope Analysis",
     "type": "entity",
     "box": "Requirements Processing",
     "sub_scene": null,
     "figure": "entity",
     "class": "ScopeAnalysis"
    }
   ],
   "boxes": [
    {
     "label": "Requirements Processing",
     "participants": [
      "AIAssistant",
      "Sanitize",
      "Ingest",
      "Merge",
      "GoalsExtraction",
      "W5HAnalysisStep",
      "ScopeMinimization",
      "SourceMaterial",
      "SanitizedRequirements",
      "RequirementsSet",
      "W5HAnalysis",
      "ScopeAnalysis"
     ]
    }
   ],
   "steps": [
    {
     "from": "RequirementSource",
     "to": "Developer",
     "text": "Supply documents and needs",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 0,
     "items": []
    },
    {
     "from": "Developer",
     "to": "RequirementsProcessing",
     "text": "Process the requirements",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 1,
     "items": []
    },
    {
     "from": "RequirementsProcessing",
     "to": "AIAssistant",
     "text": "Process the requirements",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 2,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "Sanitize",
     "text": "Clean the source",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 3,
     "items": []
    },
    {
     "from": "Sanitize",
     "to": "SourceMaterial",
     "text": "Read the original",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 4,
     "items": [
      {
       "entity": "SourceMaterial",
       "class": "SourceMaterial",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "Sanitize",
     "to": "SanitizedRequirements",
     "text": "Write cleaned text and report",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 5,
     "items": [
      {
       "entity": "SanitizedRequirements",
       "class": "SanitizedRequirements",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "Ingest",
     "text": "Ingest the requirements",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 6,
     "items": []
    },
    {
     "from": "Ingest",
     "to": "SourceMaterial",
     "text": "Read each source in full",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 7,
     "items": [
      {
       "entity": "SourceMaterial",
       "class": "SourceMaterial",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "Ingest",
     "to": "RequirementsSet",
     "text": "Write numbered requirements",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 8,
     "items": [
      {
       "entity": "RequirementsSet",
       "class": "RequirementsSet",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "Merge",
     "text": "Merge the sources",
     "arrow": "->>",
     "kind": "request",
     "block": "b2",
     "branch": 0,
     "n": 9,
     "items": []
    },
    {
     "from": "Merge",
     "to": "RequirementsSet",
     "text": "Write the unified set and conflicts",
     "arrow": "->>",
     "kind": "request",
     "block": "b2",
     "branch": 0,
     "n": 10,
     "items": [
      {
       "entity": "RequirementsSet",
       "class": "RequirementsSet",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "GoalsExtraction",
     "text": "Extract the goals",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 11,
     "items": []
    },
    {
     "from": "GoalsExtraction",
     "to": "RequirementsSet",
     "text": "Write goals, criteria and KPIs",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 12,
     "items": [
      {
       "entity": "RequirementsSet",
       "class": "RequirementsSet",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "W5HAnalysisStep",
     "text": "Analyse Who, What, When, Where, Why, How",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 13,
     "items": []
    },
    {
     "from": "W5HAnalysisStep",
     "to": "W5HAnalysis",
     "text": "Write the analysis",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 14,
     "items": [
      {
       "entity": "W5HAnalysis",
       "class": "W5HAnalysis",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "ScopeMinimization",
     "text": "Find the minimum viable scope",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 15,
     "items": []
    },
    {
     "from": "ScopeMinimization",
     "to": "ScopeAnalysis",
     "text": "Write features and MVP",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 16,
     "items": [
      {
       "entity": "ScopeAnalysis",
       "class": "ScopeAnalysis",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "RequirementsProcessing",
     "text": "Requirements and goals ready",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 17,
     "items": [
      {
       "entity": "SanitizedRequirements",
       "class": "SanitizedRequirements",
       "role": "carry",
       "written_at": 5
      },
      {
       "entity": "RequirementsSet",
       "class": "RequirementsSet",
       "role": "carry",
       "written_at": 8
      },
      {
       "entity": "W5HAnalysis",
       "class": "W5HAnalysis",
       "role": "carry",
       "written_at": 14
      },
      {
       "entity": "ScopeAnalysis",
       "class": "ScopeAnalysis",
       "role": "carry",
       "written_at": 16
      }
     ]
    },
    {
     "from": "RequirementsProcessing",
     "to": "Developer",
     "text": "Requirements and goals ready",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 18,
     "items": [
      {
       "entity": "SanitizedRequirements",
       "class": "SanitizedRequirements",
       "role": "carry",
       "written_at": 5
      },
      {
       "entity": "RequirementsSet",
       "class": "RequirementsSet",
       "role": "carry",
       "written_at": 8
      },
      {
       "entity": "W5HAnalysis",
       "class": "W5HAnalysis",
       "role": "carry",
       "written_at": 14
      },
      {
       "entity": "ScopeAnalysis",
       "class": "ScopeAnalysis",
       "role": "carry",
       "written_at": 16
      }
     ]
    },
    {
     "from": "Developer",
     "to": "RequirementSource",
     "text": "Confirm open questions",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 19,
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
       "label": "Source mixes business needs with implementation detail",
       "first": 3,
       "last": 5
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
       "label": "Several overlapping sources",
       "first": 9,
       "last": 10
      }
     ]
    }
   ],
   "documents": {
    "flow": {
     "path": "OrgDocument/orgModel/01/02/process.md",
     "text": "<!-- Identifier: P-02 -->\n\n# 02 - Requirements Processing Boundary — Process Flow\n\n**Hierarchy Level**: 1\n\n```mermaid\nflowchart TD\n    A[Source material received] --> Q1{Mixed with implementation detail?}\n    Q1 -->|Yes| S1[1. Sanitize the source]\n    S1 --> S2\n    Q1 -->|No| S2[2. Ingest the requirements]\n    S2 --> Q2{Several overlapping sources?}\n    Q2 -->|Yes| S3[3. Merge the sources]\n    S3 --> S4\n    Q2 -->|No| S4[4. Extract the goals]\n    S4 --> S5[5. Analyse W5H]\n    S5 --> S6[6. Find the minimum viable scope]\n    S6 --> Z[Ready for domain analysis and planning]\n```\n\n## Process Description\n\n### 1. Sanitize the source\nRemove or reclassify infrastructure, implementation and operational detail, and report each change.\n\n**Skill**: edps-requirements-sanitize. **Test cases**: [tc-req-001](test-cases/tc-req-001.md)\n\n### 2. Ingest the requirements\nRead each source in full and write one atomic, tagged, traced requirement per need.\n\n**Skill**: edps-requirements-ingest. **Test cases**: [tc-req-002](test-cases/tc-req-002.md), [tc-req-003](test-cases/tc-req-003.md)\n\n### 3. Merge the sources\nCombine overlapping sources into one set, resolving duplicates and recording conflicts.\n\n**Skill**: edps-requirements-merge. **Test cases**: [tc-merge-001](test-cases/tc-merge-001.md), [tc-merge-002](test-cases/tc-merge-002.md), [tc-merge-003](test-cases/tc-merge-003.md), [tc-merge-004](test-cases/tc-merge-004.md)\n\n### 4. Extract the goals\nWrite the goal, success criteria, KPIs, constraints, assumptions and open questions, each citing requirements.\n\n**Skill**: edps-goals-extract. **Test cases**: [tc-req-004](test-cases/tc-req-004.md)\n\n### 5. Analyse W5H\nAnalyse the requirements along Who, What, When, Where, Why and How, and list the gaps.\n\n**Skill**: edps-process-w5h. **Test cases**: [tc-req-005](test-cases/tc-req-005.md)\n\n### 6. Find the minimum viable scope\nGroup requirements into features and choose the MVP set by value and dependencies.\n\n**Skill**: edps-process-scopemin. **Test cases**: [tc-req-006](test-cases/tc-req-006.md)\n"
    },
    "domain_model": {
     "path": "OrgDocument/orgModel/01/02/domain-model.md",
     "text": "<!-- Identifier: D-02 -->\n\n# 02 - Requirements Processing Boundary — Domain Model\n\n**Hierarchy Level**: 1\n\nRequirementsSet is organization master data, defined in [the organization's domain model](../../domain-model.md) and referenced here by name. The other classes are this stage's artifacts; they replace model 01's RequirementsMerger class and its unnamed Analysis Artifacts participant (PRJ-10 DD-002).\n\n## Domain Class Diagram\n\n```mermaid\nclassDiagram\n    class SourceMaterial:::entity {\n        +fileName: string\n        +format: string\n        +receivedOn: date\n    }\n    class SanitizedRequirements:::entity {\n        +text: path\n        +report: path\n        +removedItems: list\n    }\n    class RequirementsSet:::entity\n    class Requirement:::entity {\n        +id: string\n        +text: string\n        +sourceFile: string\n        +locationHint: string\n        +tags: list\n        +confidence: float\n    }\n    class W5HAnalysis:::entity {\n        +who: list\n        +what: list\n        +when: list\n        +where: list\n        +why: list\n        +how: list\n        +gaps: list\n    }\n    class ScopeAnalysis:::entity {\n        +features: list\n        +mvpFeatures: list\n        +deferred: list\n    }\n    RequirementsSet \"1\" *-- \"1..*\" Requirement : holds\n    W5HAnalysis --> RequirementsSet : analyses\n    ScopeAnalysis --> RequirementsSet : analyses\n    SanitizedRequirements --> SourceMaterial : cleaned from\n    Requirement --> SourceMaterial : traced to\n\n    classDef actor fill:#e1f5fe\n    classDef entity fill:#f3e5f5\n    classDef enum fill:#fff3e0\n    classDef ai fill:#e8f5e8\n```\n\n## Entities\n\n| Class | What it is | Defined | Owner |\n|---|---|---|---|\n| SourceMaterial | An original document | here | SourceMaterial |\n| SanitizedRequirements | A cleaned source and its report | here | Sanitize |\n| Requirement | One atomic requirement | here | Ingest |\n| W5HAnalysis | The six-dimension analysis | here | W5HAnalysisStep |\n| ScopeAnalysis | Features and the MVP | here | ScopeMinimization |\n\n## Relationships to Other Models\n\n- W5HAnalysis and ScopeAnalysis **analyse** RequirementsSet ([the organization's domain model](../../domain-model.md)).\n- [03 Domain Analysis](../03/main.md) and [04 Planning](../04/main.md) read RequirementsSet.\n\n## Business Rules\n\n1. Requirement ids are permanent: a re-ingest keeps them, and a removed id is never reused.\n2. No requirement, target or KPI is invented; what the sources leave open becomes an open question.\n3. Every goal, criterion and KPI cites at least one requirement.\n4. A source that mixes business needs with implementation detail is sanitized before ingestion.\n"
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
