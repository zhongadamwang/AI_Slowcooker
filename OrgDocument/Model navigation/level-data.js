/* Model navigation level data for the organization level: its map and scene data. Written by the build. */
((window.ModelNavigation = window.ModelNavigation || {}).levels = window.ModelNavigation.levels || {})[""] = {
 "folder": "",
 "map": {
  "format": "org-model-map-level",
  "format_version": "3.0",
  "folder": "",
  "model": {
   "id": "organisation",
   "name": "Organisation",
   "process": null,
   "level": 0,
   "parent": null,
   "children": [
    "edps-skill-development-process",
    "ui-prototype-skill-development-process",
    "org-model-maintenance-and-viewing"
   ],
   "boundary": null,
   "diagram": null,
   "domain_model": "OrgDocument/orgModel/domain-model.md",
   "boundaries": [
    "organisation#Organization master data"
   ],
   "entities": [
    "organisation/AIAgentSkill",
    "organisation/DomainConcepts",
    "organisation/HierarchyMetadata",
    "organisation/OrgModel",
    "organisation/OrgModelMapPage",
    "organisation/ProjectRecord",
    "organisation/RequirementsSet",
    "organisation/SkillCategory",
    "organisation/TaskBreakdown"
   ],
   "placeholders": [],
   "linked_models": [],
   "child_boundaries": {
    "edps-skill-development-process": null,
    "ui-prototype-skill-development-process": null,
    "org-model-maintenance-and-viewing": null
   }
  },
  "boundaries": [
   {
    "id": "organisation#Organization master data",
    "model": "organisation",
    "label": "Organization master data",
    "color": null,
    "entities": [
     "organisation/AIAgentSkill",
     "organisation/DomainConcepts",
     "organisation/HierarchyMetadata",
     "organisation/OrgModel",
     "organisation/OrgModelMapPage",
     "organisation/ProjectRecord",
     "organisation/RequirementsSet",
     "organisation/SkillCategory",
     "organisation/TaskBreakdown"
    ],
    "participant_count": 9
   }
  ],
  "entities": [
   {
    "id": "organisation/AIAgentSkill",
    "model": "organisation",
    "boundary": "organisation#Organization master data",
    "name": "AI Agent Skill",
    "participant": "AIAgentSkill",
    "class": "AIAgentSkill",
    "class_source": "OrgDocument/orgModel/domain-model.md",
    "properties": [
     {
      "name": "skillId",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "name",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "category",
      "type": "SkillCategory",
      "visibility": "public",
      "description": null
     },
     {
      "name": "skillFile",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "gateFile",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "scripts",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [
     "runGate()"
    ],
    "owner": "Organization",
    "placed_under": null,
    "home": null
   },
   {
    "id": "organisation/DomainConcepts",
    "model": "organisation",
    "boundary": "organisation#Organization master data",
    "name": "Domain Concepts",
    "participant": "DomainConcepts",
    "class": "DomainConcepts",
    "class_source": "OrgDocument/orgModel/domain-model.md",
    "properties": [
     {
      "name": "entities",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "concepts",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "terminology",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "alignment",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "relationships",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "Organization",
    "placed_under": null,
    "home": null
   },
   {
    "id": "organisation/HierarchyMetadata",
    "model": "organisation",
    "boundary": "organisation#Organization master data",
    "name": "Hierarchy Metadata",
    "participant": "HierarchyMetadata",
    "class": "HierarchyMetadata",
    "class_source": "OrgDocument/orgModel/domain-model.md",
    "properties": [
     {
      "name": "rootProcess",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "schemaVersion",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "nodes",
      "type": "ProcessNode[]",
      "visibility": "public",
      "description": null
     },
     {
      "name": "hierarchyStatistics",
      "type": "object",
      "visibility": "public",
      "description": null
     },
     {
      "name": "lastUpdated",
      "type": "date",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "Organization",
    "placed_under": null,
    "home": null
   },
   {
    "id": "organisation/OrgModel",
    "model": "organisation",
    "boundary": "organisation#Organization master data",
    "name": "Org Model",
    "participant": "OrgModel",
    "class": "OrgModel",
    "class_source": "OrgDocument/orgModel/domain-model.md",
    "properties": [
     {
      "name": "rootPath",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "processes",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "hierarchyIndex",
      "type": "path",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "Organization",
    "placed_under": null,
    "home": null
   },
   {
    "id": "organisation/OrgModelMapPage",
    "model": "organisation",
    "boundary": "organisation#Organization master data",
    "name": "Org Model Map Page",
    "participant": "OrgModelMapPage",
    "class": "OrgModelMapPage",
    "class_source": "OrgDocument/orgModel/domain-model.md",
    "properties": [
     {
      "name": "path",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "models",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "entities",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "warnings",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "Organization",
    "placed_under": null,
    "home": null
   },
   {
    "id": "organisation/ProjectRecord",
    "model": "organisation",
    "boundary": "organisation#Organization master data",
    "name": "Project Record",
    "participant": "ProjectRecord",
    "class": "ProjectRecord",
    "class_source": "OrgDocument/orgModel/domain-model.md",
    "properties": [
     {
      "name": "projectId",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "name",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "archetype",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "collaborationMode",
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
      "name": "projectPlan",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "taskTracking",
      "type": "path",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "Organization",
    "placed_under": null,
    "home": null
   },
   {
    "id": "organisation/RequirementsSet",
    "model": "organisation",
    "boundary": "organisation#Organization master data",
    "name": "Requirements Set",
    "participant": "RequirementsSet",
    "class": "RequirementsSet",
    "class_source": "OrgDocument/orgModel/domain-model.md",
    "properties": [
     {
      "name": "requirements",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "goals",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "successCriteria",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "sourceFiles",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "glossarySuspects",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "Organization",
    "placed_under": null,
    "home": null
   },
   {
    "id": "organisation/SkillCategory",
    "model": "organisation",
    "boundary": "organisation#Organization master data",
    "name": "Skill Category",
    "participant": "SkillCategory",
    "class": "SkillCategory",
    "class_source": "OrgDocument/orgModel/domain-model.md",
    "properties": [
     {
      "name": "ProjectInitialization",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "RequirementsProcessing",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "DomainAnalysis",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "Planning",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "DesignVisualization",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "ProcessChangeManagement",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "ModelIntegration",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "ComplianceValidation",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "ExternalIntegration",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "OrchestrationMeta",
      "type": null,
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "Organization",
    "placed_under": null,
    "home": null
   },
   {
    "id": "organisation/TaskBreakdown",
    "model": "organisation",
    "boundary": "organisation#Organization master data",
    "name": "Task Breakdown",
    "participant": "TaskBreakdown",
    "class": "TaskBreakdown",
    "class_source": "OrgDocument/orgModel/domain-model.md",
    "properties": [
     {
      "name": "tasks",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "estimates",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "schedule",
      "type": "path",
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
      "name": "milestones",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "dependencies",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "phases",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "Organization",
    "placed_under": null,
    "home": null
   }
  ],
  "far_entities": [],
  "relationships": [
   {
    "id": "organisation:AIAgentSkill->SkillCategory:1",
    "model": "organisation",
    "kind": "association",
    "label": "belongs to",
    "source_class": "AIAgentSkill",
    "target_class": "SkillCategory",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "organisation/AIAgentSkill",
    "target_entity": "organisation/SkillCategory",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "organisation:DomainConcepts->OrgModel:1",
    "model": "organisation",
    "kind": "association",
    "label": "aligned with",
    "source_class": "DomainConcepts",
    "target_class": "OrgModel",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "organisation/DomainConcepts",
    "target_entity": "organisation/OrgModel",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "organisation:DomainConcepts->RequirementsSet:1",
    "model": "organisation",
    "kind": "association",
    "label": "extracted from",
    "source_class": "DomainConcepts",
    "target_class": "RequirementsSet",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "organisation/DomainConcepts",
    "target_entity": "organisation/RequirementsSet",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "organisation:HierarchyMetadata->OrgModel:1",
    "model": "organisation",
    "kind": "association",
    "label": "describes",
    "source_class": "HierarchyMetadata",
    "target_class": "OrgModel",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "organisation/HierarchyMetadata",
    "target_entity": "organisation/OrgModel",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "organisation:OrgModel->DomainConcepts:1",
    "model": "organisation",
    "kind": "association",
    "label": "models",
    "source_class": "OrgModel",
    "target_class": "DomainConcepts",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "organisation/OrgModel",
    "target_entity": "organisation/DomainConcepts",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "organisation:OrgModelMapPage->HierarchyMetadata:1",
    "model": "organisation",
    "kind": "association",
    "label": "built from",
    "source_class": "OrgModelMapPage",
    "target_class": "HierarchyMetadata",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "organisation/OrgModelMapPage",
    "target_entity": "organisation/HierarchyMetadata",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "organisation:ProjectRecord->AIAgentSkill:1",
    "model": "organisation",
    "kind": "association",
    "label": "builds or changes",
    "source_class": "ProjectRecord",
    "target_class": "AIAgentSkill",
    "source_cardinality": "1",
    "target_cardinality": "1..*",
    "source_entity": "organisation/ProjectRecord",
    "target_entity": "organisation/AIAgentSkill",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "organisation:ProjectRecord->DomainConcepts:1",
    "model": "organisation",
    "kind": "composition",
    "label": "holds",
    "source_class": "ProjectRecord",
    "target_class": "DomainConcepts",
    "source_cardinality": "1",
    "target_cardinality": "0..1",
    "source_entity": "organisation/ProjectRecord",
    "target_entity": "organisation/DomainConcepts",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "organisation:ProjectRecord->RequirementsSet:1",
    "model": "organisation",
    "kind": "composition",
    "label": "holds",
    "source_class": "ProjectRecord",
    "target_class": "RequirementsSet",
    "source_cardinality": "1",
    "target_cardinality": "1",
    "source_entity": "organisation/ProjectRecord",
    "target_entity": "organisation/RequirementsSet",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "organisation:ProjectRecord->TaskBreakdown:1",
    "model": "organisation",
    "kind": "composition",
    "label": "holds",
    "source_class": "ProjectRecord",
    "target_class": "TaskBreakdown",
    "source_cardinality": "1",
    "target_cardinality": "1",
    "source_entity": "organisation/ProjectRecord",
    "target_entity": "organisation/TaskBreakdown",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "organisation:TaskBreakdown->RequirementsSet:1",
    "model": "organisation",
    "kind": "association",
    "label": "traces to",
    "source_class": "TaskBreakdown",
    "target_class": "RequirementsSet",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "organisation/TaskBreakdown",
    "target_entity": "organisation/RequirementsSet",
    "cross_boundary": false,
    "cross_model": false
   }
  ],
  "placeholders": [],
  "classes": [
   {
    "class": "AIAgentSkill",
    "properties": [
     {
      "name": "skillId",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "name",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "category",
      "type": "SkillCategory",
      "visibility": "public",
      "description": null
     },
     {
      "name": "skillFile",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "gateFile",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "scripts",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [
     "runGate()"
    ]
   },
   {
    "class": "DomainConcepts",
    "properties": [
     {
      "name": "entities",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "concepts",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "terminology",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "alignment",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "relationships",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "HierarchyMetadata",
    "properties": [
     {
      "name": "rootProcess",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "schemaVersion",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "nodes",
      "type": "ProcessNode[]",
      "visibility": "public",
      "description": null
     },
     {
      "name": "hierarchyStatistics",
      "type": "object",
      "visibility": "public",
      "description": null
     },
     {
      "name": "lastUpdated",
      "type": "date",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "OrgModel",
    "properties": [
     {
      "name": "rootPath",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "processes",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "hierarchyIndex",
      "type": "path",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "OrgModelMapPage",
    "properties": [
     {
      "name": "path",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "models",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "entities",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "warnings",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "ProjectRecord",
    "properties": [
     {
      "name": "projectId",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "name",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "archetype",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "collaborationMode",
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
      "name": "projectPlan",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "taskTracking",
      "type": "path",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "RequirementsSet",
    "properties": [
     {
      "name": "requirements",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "goals",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "successCriteria",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "sourceFiles",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "glossarySuspects",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "SkillCategory",
    "properties": [
     {
      "name": "ProjectInitialization",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "RequirementsProcessing",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "DomainAnalysis",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "Planning",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "DesignVisualization",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "ProcessChangeManagement",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "ModelIntegration",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "ComplianceValidation",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "ExternalIntegration",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "OrchestrationMeta",
      "type": null,
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "TaskBreakdown",
    "properties": [
     {
      "name": "tasks",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "estimates",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "schedule",
      "type": "path",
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
      "name": "milestones",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "dependencies",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "phases",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   }
  ],
  "class_homes": [],
  "warnings": []
 },
 "scene": {
  "format": "process-navigator-level",
  "format_version": "2.0",
  "folder": "",
  "scene": null,
  "processes": [
   {
    "id": "01",
    "name": "EDPS Skill Development Process"
   },
   {
    "id": "02",
    "name": "UI Prototype Skill Development Process"
   },
   {
    "id": "03",
    "name": "Org Model Maintenance and Viewing"
   }
  ],
  "shared": [],
  "warnings": []
 }
};
