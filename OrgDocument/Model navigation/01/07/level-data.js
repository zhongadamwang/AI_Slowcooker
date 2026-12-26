/* Model navigation level data for 01/07: its map and scene data. Written by the build. */
((window.ModelNavigation = window.ModelNavigation || {}).levels = window.ModelNavigation.levels || {})["01/07"] = {
 "folder": "01/07",
 "map": {
  "format": "org-model-map-level",
  "format_version": "3.0",
  "folder": "01/07",
  "model": {
   "id": "edps-skill-development-process/ComplianceValidation",
   "name": "Compliance and Validation Boundary",
   "process": "edps-skill-development-process",
   "level": 2,
   "parent": "edps-skill-development-process",
   "children": [],
   "boundary": "edps-skill-development-process#EDPS Skill Development",
   "diagram": "OrgDocument/orgModel/01/07/collaboration.md",
   "domain_model": "OrgDocument/orgModel/01/07/domain-model.md",
   "boundaries": [
    "edps-skill-development-process/ComplianceValidation#Compliance and Validation"
   ],
   "entities": [
    "edps-skill-development-process/HierarchyValidationReport",
    "edps-skill-development-process/ComplianceReport",
    "edps-skill-development-process/IntegrationTestReport",
    "edps-skill-development-process/OrgModel",
    "edps-skill-development-process/AIAgentSkill"
   ],
   "placeholders": [],
   "linked_models": [
    "01",
    "01/03",
    "01/05",
    "01/05/01",
    "01/06",
    "01/08"
   ],
   "child_boundaries": {}
  },
  "boundaries": [
   {
    "id": "edps-skill-development-process/ComplianceValidation#Compliance and Validation",
    "model": "edps-skill-development-process/ComplianceValidation",
    "label": "Compliance and Validation",
    "color": null,
    "entities": [
     "edps-skill-development-process/HierarchyValidationReport",
     "edps-skill-development-process/ComplianceReport",
     "edps-skill-development-process/IntegrationTestReport",
     "edps-skill-development-process/OrgModel",
     "edps-skill-development-process/AIAgentSkill"
    ],
    "participant_count": 6
   }
  ],
  "entities": [
   {
    "id": "edps-skill-development-process/HierarchyValidationReport",
    "model": "edps-skill-development-process/ComplianceValidation",
    "boundary": "edps-skill-development-process/ComplianceValidation#Compliance and Validation",
    "name": "Hierarchy Validation Report",
    "participant": "HierarchyValidationReport",
    "class": "HierarchyValidationReport",
    "class_source": "OrgDocument/orgModel/01/07/domain-model.md",
    "properties": [
     {
      "name": "groups",
      "type": "ValidationGroup[]",
      "visibility": "public",
      "description": null
     },
     {
      "name": "errors",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "autoFixes",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "HierarchyValidationCheck",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/ComplianceReport",
    "model": "edps-skill-development-process/ComplianceValidation",
    "boundary": "edps-skill-development-process/ComplianceValidation#Compliance and Validation",
    "name": "Compliance Report",
    "participant": "ComplianceReport",
    "class": "ComplianceReport",
    "class_source": "OrgDocument/orgModel/01/07/domain-model.md",
    "properties": [
     {
      "name": "score",
      "type": "float",
      "visibility": "public",
      "description": null
     },
     {
      "name": "classification",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "groups",
      "type": "ComplianceGroup[]",
      "visibility": "public",
      "description": null
     },
     {
      "name": "remediation",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "ComplianceCheck",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/IntegrationTestReport",
    "model": "edps-skill-development-process/ComplianceValidation",
    "boundary": "edps-skill-development-process/ComplianceValidation#Compliance and Validation",
    "name": "Integration Test Report",
    "participant": "IntegrationTestReport",
    "class": "IntegrationTestReport",
    "class_source": "OrgDocument/orgModel/01/07/domain-model.md",
    "properties": [
     {
      "name": "passed",
      "type": "int",
      "visibility": "public",
      "description": null
     },
     {
      "name": "total",
      "type": "int",
      "visibility": "public",
      "description": null
     },
     {
      "name": "failures",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "SuiteTesting",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/OrgModel",
    "model": "edps-skill-development-process/ComplianceValidation",
    "boundary": "edps-skill-development-process/ComplianceValidation#Compliance and Validation",
    "name": "Org Model",
    "participant": "OrgModel",
    "class": "OrgModel",
    "class_source": "OrgDocument/orgModel/domain-model.md",
    "properties": [],
    "operations": [],
    "owner": "Organization",
    "placed_under": null,
    "home": ""
   },
   {
    "id": "edps-skill-development-process/AIAgentSkill",
    "model": "edps-skill-development-process/ComplianceValidation",
    "boundary": "edps-skill-development-process/ComplianceValidation#Compliance and Validation",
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
    "id": "edps-skill-development-process/DomainAlignment",
    "model": "edps-skill-development-process/DomainAnalysis",
    "name": "Domain Alignment",
    "class": "DomainAlignment"
   },
   {
    "id": "edps-skill-development-process/DomainConcepts",
    "model": "edps-skill-development-process",
    "name": "Domain Concepts",
    "class": "DomainConcepts"
   },
   {
    "id": "edps-skill-development-process/HierarchyMetadata",
    "model": "edps-skill-development-process/ProcessModeling",
    "name": "Hierarchy Metadata",
    "class": "HierarchyMetadata"
   },
   {
    "id": "edps-skill-development-process/ImpactReport",
    "model": "edps-skill-development-process/ChangeIntegration",
    "name": "Impact Report",
    "class": "ImpactReport"
   },
   {
    "id": "edps-skill-development-process/IntegrationPlan",
    "model": "edps-skill-development-process/ChangeIntegration",
    "name": "Integration Plan",
    "class": "IntegrationPlan"
   },
   {
    "id": "edps-skill-development-process/ModelFolder",
    "model": "edps-skill-development-process/DesignVisualization",
    "name": "Model Folder",
    "class": "ModelFolder"
   },
   {
    "id": "edps-skill-development-process/OrgModelUpdatePlan",
    "model": "edps-skill-development-process/ChangeIntegration",
    "name": "Org Model Update Plan",
    "class": "OrgModelUpdatePlan"
   },
   {
    "id": "edps-skill-development-process/ProjectRecord",
    "model": "edps-skill-development-process",
    "name": "Project Record",
    "class": "ProjectRecord"
   },
   {
    "id": "edps-skill-development-process/ProjectState",
    "model": "edps-skill-development-process/OrchestrationMeta",
    "name": "Project State",
    "class": "ProjectState"
   },
   {
    "id": "edps-skill-development-process/SkillRegistry",
    "model": "edps-skill-development-process/OrchestrationMeta",
    "name": "Skill Registry",
    "class": "SkillRegistry"
   }
  ],
  "relationships": [
   {
    "id": "edps-skill-development-process/ChangeIntegration:ImpactReport->OrgModel:1",
    "model": "edps-skill-development-process/ChangeIntegration",
    "kind": "association",
    "label": "traces through",
    "source_class": "ImpactReport",
    "target_class": "OrgModel",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/ImpactReport",
    "target_entity": "edps-skill-development-process/OrgModel",
    "cross_boundary": true,
    "cross_model": true
   },
   {
    "id": "edps-skill-development-process/ChangeIntegration:IntegrationPlan->OrgModel:1",
    "model": "edps-skill-development-process/ChangeIntegration",
    "kind": "association",
    "label": "targets",
    "source_class": "IntegrationPlan",
    "target_class": "OrgModel",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/IntegrationPlan",
    "target_entity": "edps-skill-development-process/OrgModel",
    "cross_boundary": true,
    "cross_model": true
   },
   {
    "id": "edps-skill-development-process/ChangeIntegration:OrgModelUpdatePlan->OrgModel:1",
    "model": "edps-skill-development-process/ChangeIntegration",
    "kind": "association",
    "label": "changes",
    "source_class": "OrgModelUpdatePlan",
    "target_class": "OrgModel",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/OrgModelUpdatePlan",
    "target_entity": "edps-skill-development-process/OrgModel",
    "cross_boundary": true,
    "cross_model": true
   },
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
    "id": "edps-skill-development-process/ComplianceValidation:CheckReport->OrgModel:1",
    "model": "edps-skill-development-process/ComplianceValidation",
    "kind": "association",
    "label": "checks",
    "source_class": "CheckReport",
    "target_class": "OrgModel",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": null,
    "target_entity": "edps-skill-development-process/OrgModel",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/ComplianceValidation:ComplianceReport->CheckReport:1",
    "model": "edps-skill-development-process/ComplianceValidation",
    "kind": "inheritance",
    "label": null,
    "source_class": "ComplianceReport",
    "target_class": "CheckReport",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/ComplianceReport",
    "target_entity": null,
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/ComplianceValidation:ComplianceReport->ComplianceGroup:1",
    "model": "edps-skill-development-process/ComplianceValidation",
    "kind": "association",
    "label": "grouped by",
    "source_class": "ComplianceReport",
    "target_class": "ComplianceGroup",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/ComplianceReport",
    "target_entity": null,
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/ComplianceValidation:ComplianceReport->HierarchyValidationReport:1",
    "model": "edps-skill-development-process/ComplianceValidation",
    "kind": "association",
    "label": "uses",
    "source_class": "ComplianceReport",
    "target_class": "HierarchyValidationReport",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/ComplianceReport",
    "target_entity": "edps-skill-development-process/HierarchyValidationReport",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/ComplianceValidation:ComplianceReport->OrgModel:1",
    "model": "edps-skill-development-process/ComplianceValidation",
    "kind": "association",
    "label": "checks",
    "source_class": "ComplianceReport",
    "target_class": "OrgModel",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/ComplianceReport",
    "target_entity": "edps-skill-development-process/OrgModel",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/ComplianceValidation:HierarchyValidationReport->CheckReport:1",
    "model": "edps-skill-development-process/ComplianceValidation",
    "kind": "inheritance",
    "label": null,
    "source_class": "HierarchyValidationReport",
    "target_class": "CheckReport",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/HierarchyValidationReport",
    "target_entity": null,
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/ComplianceValidation:HierarchyValidationReport->OrgModel:1",
    "model": "edps-skill-development-process/ComplianceValidation",
    "kind": "association",
    "label": "checks",
    "source_class": "HierarchyValidationReport",
    "target_class": "OrgModel",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/HierarchyValidationReport",
    "target_entity": "edps-skill-development-process/OrgModel",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/ComplianceValidation:HierarchyValidationReport->ValidationGroup:1",
    "model": "edps-skill-development-process/ComplianceValidation",
    "kind": "association",
    "label": "grouped by",
    "source_class": "HierarchyValidationReport",
    "target_class": "ValidationGroup",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/HierarchyValidationReport",
    "target_entity": null,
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
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/ComplianceValidation:IntegrationTestReport->CheckReport:1",
    "model": "edps-skill-development-process/ComplianceValidation",
    "kind": "inheritance",
    "label": null,
    "source_class": "IntegrationTestReport",
    "target_class": "CheckReport",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/IntegrationTestReport",
    "target_entity": null,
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
    "id": "edps-skill-development-process/DomainAnalysis:DomainAlignment->OrgModel:1",
    "model": "edps-skill-development-process/DomainAnalysis",
    "kind": "association",
    "label": "compares with",
    "source_class": "DomainAlignment",
    "target_class": "OrgModel",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/DomainAlignment",
    "target_entity": "edps-skill-development-process/OrgModel",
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
    "cross_boundary": true,
    "cross_model": true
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
    "cross_boundary": true,
    "cross_model": true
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
    "id": "organisation:DomainConcepts->OrgModel:1@edps-skill-development-process",
    "model": "organisation",
    "kind": "association",
    "label": "aligned with",
    "source_class": "DomainConcepts",
    "target_class": "OrgModel",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/DomainConcepts",
    "target_entity": "edps-skill-development-process/OrgModel",
    "cross_boundary": true,
    "cross_model": true
   },
   {
    "id": "organisation:HierarchyMetadata->OrgModel:1@edps-skill-development-process",
    "model": "organisation",
    "kind": "association",
    "label": "describes",
    "source_class": "HierarchyMetadata",
    "target_class": "OrgModel",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/HierarchyMetadata",
    "target_entity": "edps-skill-development-process/OrgModel",
    "cross_boundary": true,
    "cross_model": true
   },
   {
    "id": "organisation:OrgModel->DomainConcepts:1@edps-skill-development-process",
    "model": "organisation",
    "kind": "association",
    "label": "models",
    "source_class": "OrgModel",
    "target_class": "DomainConcepts",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/OrgModel",
    "target_entity": "edps-skill-development-process/DomainConcepts",
    "cross_boundary": true,
    "cross_model": true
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
   }
  ],
  "placeholders": [],
  "classes": [
   {
    "class": "CheckReport",
    "properties": [
     {
      "name": "checkType",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "result",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "findings",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "target",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "checkedOn",
      "type": "date",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "ComplianceGroup",
    "properties": [
     {
      "name": "GROUP_A_BOUNDARY",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "GROUP_B_HIERARCHY",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "GROUP_C_EVOLUTIONARY",
      "type": null,
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "ComplianceReport",
    "properties": [
     {
      "name": "score",
      "type": "float",
      "visibility": "public",
      "description": null
     },
     {
      "name": "classification",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "groups",
      "type": "ComplianceGroup[]",
      "visibility": "public",
      "description": null
     },
     {
      "name": "remediation",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "HierarchyValidationReport",
    "properties": [
     {
      "name": "groups",
      "type": "ValidationGroup[]",
      "visibility": "public",
      "description": null
     },
     {
      "name": "errors",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "autoFixes",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "IntegrationTestReport",
    "properties": [
     {
      "name": "passed",
      "type": "int",
      "visibility": "public",
      "description": null
     },
     {
      "name": "total",
      "type": "int",
      "visibility": "public",
      "description": null
     },
     {
      "name": "failures",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "ValidationGroup",
    "properties": [
     {
      "name": "HV_TYPE_CONSISTENCY",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "HX_CROSS_REFERENCE",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "HN_NAMING_STRUCTURE",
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
    "class": "ComplianceGroup",
    "process": "edps-skill-development-process",
    "model": "edps-skill-development-process/ComplianceValidation"
   },
   {
    "class": "SkillCategory",
    "process": "edps-skill-development-process",
    "model": "organisation"
   },
   {
    "class": "ValidationGroup",
    "process": "edps-skill-development-process",
    "model": "edps-skill-development-process/ComplianceValidation"
   }
  ],
  "warnings": []
 },
 "scene": {
  "format": "process-navigator-level",
  "format_version": "2.0",
  "folder": "01/07",
  "scene": {
   "id": "01/07",
   "name": "Compliance and Validation Boundary",
   "process": "01",
   "level": 2,
   "path": "OrgDocument/orgModel/01/07/collaboration.md",
   "parent": {
    "scene": "01",
    "participant": "ComplianceValidation"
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
     "id": "ComplianceValidation",
     "label": "Compliance and Validation",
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
     "box": "Compliance and Validation",
     "sub_scene": null,
     "figure": "boundary",
     "class": null
    },
    {
     "id": "HierarchyValidationCheck",
     "label": "Hierarchy Validation Check",
     "type": "control",
     "box": "Compliance and Validation",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "ComplianceCheck",
     "label": "Compliance Check",
     "type": "control",
     "box": "Compliance and Validation",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "SuiteTesting",
     "label": "Suite Testing",
     "type": "control",
     "box": "Compliance and Validation",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "OrgModel",
     "label": "Org Model",
     "type": "entity",
     "box": "Compliance and Validation",
     "sub_scene": null,
     "figure": "entity",
     "class": "OrgModel"
    },
    {
     "id": "AIAgentSkill",
     "label": "AI Agent Skill",
     "type": "entity",
     "box": "Compliance and Validation",
     "sub_scene": null,
     "figure": "entity",
     "class": "AIAgentSkill"
    },
    {
     "id": "HierarchyValidationReport",
     "label": "Hierarchy Validation Report",
     "type": "entity",
     "box": "Compliance and Validation",
     "sub_scene": null,
     "figure": "entity",
     "class": "HierarchyValidationReport"
    },
    {
     "id": "ComplianceReport",
     "label": "Compliance Report",
     "type": "entity",
     "box": "Compliance and Validation",
     "sub_scene": null,
     "figure": "entity",
     "class": "ComplianceReport"
    },
    {
     "id": "IntegrationTestReport",
     "label": "Integration Test Report",
     "type": "entity",
     "box": "Compliance and Validation",
     "sub_scene": null,
     "figure": "entity",
     "class": "IntegrationTestReport"
    }
   ],
   "boxes": [
    {
     "label": "Compliance and Validation",
     "participants": [
      "AIAssistant",
      "HierarchyValidationCheck",
      "ComplianceCheck",
      "SuiteTesting",
      "OrgModel",
      "AIAgentSkill",
      "HierarchyValidationReport",
      "ComplianceReport",
      "IntegrationTestReport"
     ]
    }
   ],
   "steps": [
    {
     "from": "Developer",
     "to": "ComplianceValidation",
     "text": "Check the work",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 0,
     "items": []
    },
    {
     "from": "ComplianceValidation",
     "to": "AIAssistant",
     "text": "Check the work",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 1,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "HierarchyValidationCheck",
     "text": "Validate the hierarchy",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 2,
     "items": []
    },
    {
     "from": "HierarchyValidationCheck",
     "to": "OrgModel",
     "text": "Read folders, diagrams and metadata",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 3,
     "items": [
      {
       "entity": "OrgModel",
       "class": "OrgModel",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "HierarchyValidationCheck",
     "to": "HierarchyValidationReport",
     "text": "Write HV, HX and HN results",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 4,
     "items": [
      {
       "entity": "HierarchyValidationReport",
       "class": "HierarchyValidationReport",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "ComplianceCheck",
     "text": "Score EDPS compliance",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 5,
     "items": []
    },
    {
     "from": "ComplianceCheck",
     "to": "OrgModel",
     "text": "Read boundary results (group A, from 05/01)",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 6,
     "items": [
      {
       "entity": "OrgModel",
       "class": "OrgModel",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "ComplianceCheck",
     "to": "HierarchyValidationReport",
     "text": "Read the hierarchy result (group B)",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 7,
     "items": [
      {
       "entity": "HierarchyValidationReport",
       "class": "HierarchyValidationReport",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "ComplianceCheck",
     "to": "ComplianceReport",
     "text": "Write score, failures and remediation",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 8,
     "items": [
      {
       "entity": "ComplianceReport",
       "class": "ComplianceReport",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "SuiteTesting",
     "text": "Run the suite",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 9,
     "items": []
    },
    {
     "from": "SuiteTesting",
     "to": "AIAgentSkill",
     "text": "Run each skill's checks",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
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
     "from": "SuiteTesting",
     "to": "IntegrationTestReport",
     "text": "Write results",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 11,
     "items": [
      {
       "entity": "IntegrationTestReport",
       "class": "IntegrationTestReport",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "ComplianceValidation",
     "text": "Results, with each failure named",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 12,
     "items": [
      {
       "entity": "HierarchyValidationReport",
       "class": "HierarchyValidationReport",
       "role": "carry",
       "written_at": 4
      },
      {
       "entity": "ComplianceReport",
       "class": "ComplianceReport",
       "role": "carry",
       "written_at": 8
      },
      {
       "entity": "IntegrationTestReport",
       "class": "IntegrationTestReport",
       "role": "carry",
       "written_at": 11
      }
     ]
    },
    {
     "from": "ComplianceValidation",
     "to": "Developer",
     "text": "Results, with each failure named",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 13,
     "items": [
      {
       "entity": "HierarchyValidationReport",
       "class": "HierarchyValidationReport",
       "role": "carry",
       "written_at": 4
      },
      {
       "entity": "ComplianceReport",
       "class": "ComplianceReport",
       "role": "carry",
       "written_at": 8
      },
      {
       "entity": "IntegrationTestReport",
       "class": "IntegrationTestReport",
       "role": "carry",
       "written_at": 11
      }
     ]
    }
   ],
   "blocks": [],
   "documents": {
    "flow": {
     "path": "OrgDocument/orgModel/01/07/process.md",
     "text": "<!-- Identifier: P-07 -->\n\n# 07 - Compliance and Validation Boundary — Process Flow\n\n**Hierarchy Level**: 1\n\n```mermaid\nflowchart TD\n    A[Work ready for checking] --> S1[1. Validate the hierarchy]\n    S1 --> Q1{Valid?}\n    Q1 -->|No| F[Fix the models]\n    F --> S1\n    Q1 -->|Yes| S2[2. Score EDPS compliance]\n    S2 --> S3[3. Run the suite]\n    S3 --> Q2{All pass?}\n    Q2 -->|No| G[Fix and re-run]\n    G --> S3\n    Q2 -->|Yes| Z[Ready for sign-off]\n```\n\n## Process Description\n\n### 1. Validate the hierarchy\nCheck type consistency, cross-references and naming across levels; auto-fix only metadata and links.\n\n**Skill**: edps-hierarchy-validation. **Test cases**: [tc-hv-001](test-cases/tc-hv-001.md), [tc-hv-002](test-cases/tc-hv-002.md), [tc-hv-003](test-cases/tc-hv-003.md), [tc-hv-004](test-cases/tc-hv-004.md)\n\n### 2. Score EDPS compliance\nScore groups A, B and C, block B and C on an invalid hierarchy, and give remediation for each failure.\n\n**Skill**: edps-compliance. **Test cases**: [tc-compliance-001](test-cases/tc-compliance-001.md), [tc-compliance-002](test-cases/tc-compliance-002.md), [tc-compliance-003](test-cases/tc-compliance-003.md), [tc-compliance-004](test-cases/tc-compliance-004.md), [tc-compliance-005](test-cases/tc-compliance-005.md), [tc-compliance-006](test-cases/tc-compliance-006.md)\n\n### 3. Run the suite\nRun the frontmatter, gate, script and cross-reference checks of every skill.\n\n**Skill**: edps-integration-testing. **Test cases**: [tc-suite-001](test-cases/tc-suite-001.md)\n"
    },
    "domain_model": {
     "path": "OrgDocument/orgModel/01/07/domain-model.md",
     "text": "<!-- Identifier: D-07 -->\n\n# 07 - Compliance and Validation Boundary — Domain Model\n\n**Hierarchy Level**: 1\n\nOrgModel and AIAgentSkill are organization master data, defined in [the organization's domain model](../../domain-model.md) and referenced here by name. CheckReport is defined here, since only this stage writes it; the three reports here are kinds of CheckReport. They replace model 01's EDPSComplianceChecker and HierarchyValidator skill classes (DD-002); ComplianceGroup and ValidationGroup are kept.\n\n## Domain Class Diagram\n\n```mermaid\nclassDiagram\n    class OrgModel:::entity\n    class AIAgentSkill:::ai\n    class CheckReport:::entity {\n        +checkType: string\n        +result: string\n        +findings: list\n        +target: string\n        +checkedOn: date\n    }\n    class HierarchyValidationReport:::entity {\n        +groups: ValidationGroup[]\n        +errors: list\n        +autoFixes: list\n    }\n    class ComplianceReport:::entity {\n        +score: float\n        +classification: string\n        +groups: ComplianceGroup[]\n        +remediation: list\n    }\n    class IntegrationTestReport:::entity {\n        +passed: int\n        +total: int\n        +failures: list\n    }\n    class ValidationGroup:::enum {\n        <<enumeration>>\n        HV_TYPE_CONSISTENCY\n        HX_CROSS_REFERENCE\n        HN_NAMING_STRUCTURE\n    }\n    class ComplianceGroup:::enum {\n        <<enumeration>>\n        GROUP_A_BOUNDARY\n        GROUP_B_HIERARCHY\n        GROUP_C_EVOLUTIONARY\n    }\n    CheckReport --> AIAgentSkill : checks\n    CheckReport --> OrgModel : checks\n    HierarchyValidationReport --> OrgModel : checks\n    ComplianceReport --> OrgModel : checks\n    IntegrationTestReport --> AIAgentSkill : checks\n    CheckReport <|-- HierarchyValidationReport\n    CheckReport <|-- ComplianceReport\n    CheckReport <|-- IntegrationTestReport\n    ComplianceReport --> HierarchyValidationReport : uses\n    HierarchyValidationReport --> ValidationGroup : grouped by\n    ComplianceReport --> ComplianceGroup : grouped by\n\n    classDef actor fill:#e1f5fe\n    classDef entity fill:#f3e5f5\n    classDef enum fill:#fff3e0\n    classDef ai fill:#e8f5e8\n```\n\n## Entities\n\n| Class | What it is | Defined | Owner |\n|---|---|---|---|\n| CheckReport | The result of a gate, test or model check: gate output, `integration-test-report.*`, validation reports | here | ComplianceCheck |\n| HierarchyValidationReport | Hierarchy check results | here | HierarchyValidationCheck |\n| ComplianceReport | EDPS compliance score and failures | here | ComplianceCheck |\n| IntegrationTestReport | Suite results | here | SuiteTesting |\n| ValidationGroup | HV, HX, HN (kept from model 01) | here | HierarchyValidationReport |\n| ComplianceGroup | Groups A, B, C (kept from model 01) | here | ComplianceReport |\n\n## Relationships to Other Models\n\n- ComplianceReport and HierarchyValidationReport **check** OrgModel ([the organization's domain model](../../domain-model.md)).\n- Group A reads the boundary validation results written by [05/01](../05/01/main.md).\n\n## Business Rules\n\n1. Groups B and C are BLOCKED when the hierarchy is INVALID.\n2. Auto-fix repairs only metadata and navigation links, never structural errors.\n3. Every failure names its rule and the skill that fixes it.\n4. The boundary rules are owned by 05/01; this stage only calls them.\n"
    }
   }
  },
  "processes": [],
  "shared": [
   "AIAgentSkill",
   "OrgModel"
  ],
  "warnings": []
 }
};
