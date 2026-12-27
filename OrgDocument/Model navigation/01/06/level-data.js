/* Model navigation level data for 01/06: its map and scene data. Written by the build. */
((window.ModelNavigation = window.ModelNavigation || {}).levels = window.ModelNavigation.levels || {})["01/06"] = {
 "folder": "01/06",
 "map": {
  "format": "org-model-map-level",
  "format_version": "3.0",
  "folder": "01/06",
  "model": {
   "id": "edps-skill-development-process/ChangeIntegration",
   "name": "Process, Change and Model Integration Boundary",
   "process": "edps-skill-development-process",
   "level": 2,
   "parent": "edps-skill-development-process",
   "children": [],
   "boundary": "edps-skill-development-process#EDPS Skill Development",
   "diagram": "OrgDocument/orgModel/01/06/collaboration.md",
   "domain_model": "OrgDocument/orgModel/01/06/domain-model.md",
   "boundaries": [
    "edps-skill-development-process/ChangeIntegration#Process, Change and Model Integration"
   ],
   "entities": [
    "edps-skill-development-process/ChangeRecord",
    "edps-skill-development-process/ImpactReport",
    "edps-skill-development-process/ProcessMergePlan",
    "edps-skill-development-process/OrgModelUpdatePlan",
    "edps-skill-development-process/IntegrationPlan",
    "edps-skill-development-process/DomainConcepts",
    "edps-skill-development-process/OrgModel"
   ],
   "placeholders": [],
   "linked_models": [
    "01",
    "01/03",
    "01/05",
    "01/05/01",
    "01/07"
   ],
   "child_boundaries": {}
  },
  "boundaries": [
   {
    "id": "edps-skill-development-process/ChangeIntegration#Process, Change and Model Integration",
    "model": "edps-skill-development-process/ChangeIntegration",
    "label": "Process, Change and Model Integration",
    "color": null,
    "entities": [
     "edps-skill-development-process/ChangeRecord",
     "edps-skill-development-process/ImpactReport",
     "edps-skill-development-process/ProcessMergePlan",
     "edps-skill-development-process/OrgModelUpdatePlan",
     "edps-skill-development-process/IntegrationPlan",
     "edps-skill-development-process/DomainConcepts",
     "edps-skill-development-process/OrgModel"
    ],
    "participant_count": 11
   }
  ],
  "entities": [
   {
    "id": "edps-skill-development-process/ChangeRecord",
    "model": "edps-skill-development-process/ChangeIntegration",
    "boundary": "edps-skill-development-process/ChangeIntegration#Process, Change and Model Integration",
    "name": "Change Record",
    "participant": "ChangeRecord",
    "class": "ChangeRecord",
    "class_source": "OrgDocument/orgModel/01/06/domain-model.md",
    "properties": [
     {
      "name": "changeId",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "changeType",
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
      "name": "affectedRequirements",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "decision",
      "type": "string",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "ChangeRecording",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/ImpactReport",
    "model": "edps-skill-development-process/ChangeIntegration",
    "boundary": "edps-skill-development-process/ChangeIntegration#Process, Change and Model Integration",
    "name": "Impact Report",
    "participant": "ImpactReport",
    "class": "ImpactReport",
    "class_source": "OrgDocument/orgModel/01/06/domain-model.md",
    "properties": [
     {
      "name": "mode",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "riskLevel",
      "type": "RiskLevel",
      "visibility": "public",
      "description": null
     },
     {
      "name": "normalizedRiskLevel",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "criticalFlag",
      "type": "bool",
      "visibility": "public",
      "description": null
     },
     {
      "name": "affectedArtifacts",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "ImpactAnalysis",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/ProcessMergePlan",
    "model": "edps-skill-development-process/ChangeIntegration",
    "boundary": "edps-skill-development-process/ChangeIntegration#Process, Change and Model Integration",
    "name": "Process Merge Plan",
    "participant": "ProcessMergePlan",
    "class": "ProcessMergePlan",
    "class_source": "OrgDocument/orgModel/01/06/domain-model.md",
    "properties": [
     {
      "name": "newProcesses",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "placements",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "overlaps",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "ProcessMergePlanning",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/OrgModelUpdatePlan",
    "model": "edps-skill-development-process/ChangeIntegration",
    "boundary": "edps-skill-development-process/ChangeIntegration#Process, Change and Model Integration",
    "name": "Org Model Update Plan",
    "participant": "OrgModelUpdatePlan",
    "class": "OrgModelUpdatePlan",
    "class_source": "OrgDocument/orgModel/01/06/domain-model.md",
    "properties": [
     {
      "name": "topRequirements",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "documentChanges",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "TopRequirementsUpdate",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/IntegrationPlan",
    "model": "edps-skill-development-process/ChangeIntegration",
    "boundary": "edps-skill-development-process/ChangeIntegration#Process, Change and Model Integration",
    "name": "Integration Plan",
    "participant": "IntegrationPlan",
    "class": "IntegrationPlan",
    "class_source": "OrgDocument/orgModel/01/06/domain-model.md",
    "properties": [
     {
      "name": "items",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "conflicts",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "accepted",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "IntegrationPlanning",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/DomainConcepts",
    "model": "edps-skill-development-process/ChangeIntegration",
    "boundary": "edps-skill-development-process/ChangeIntegration#Process, Change and Model Integration",
    "name": "Domain Concepts",
    "participant": "DomainConcepts",
    "class": "DomainConcepts",
    "class_source": "OrgDocument/orgModel/domain-model.md",
    "properties": [],
    "operations": [],
    "owner": "Organization",
    "placed_under": null,
    "home": ""
   },
   {
    "id": "edps-skill-development-process/OrgModel",
    "model": "edps-skill-development-process/ChangeIntegration",
    "boundary": "edps-skill-development-process/ChangeIntegration#Process, Change and Model Integration",
    "name": "Org Model",
    "participant": "OrgModel",
    "class": "OrgModel",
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
    "id": "edps-skill-development-process/CollaborationDiagram",
    "model": "edps-skill-development-process/ProcessModeling",
    "name": "Collaboration Diagram",
    "class": "CollaborationDiagram"
   },
   {
    "id": "edps-skill-development-process/ComplianceReport",
    "model": "edps-skill-development-process/ComplianceValidation",
    "name": "Compliance Report",
    "class": "ComplianceReport"
   },
   {
    "id": "edps-skill-development-process/DomainAlignment",
    "model": "edps-skill-development-process/DomainAnalysis",
    "name": "Domain Alignment",
    "class": "DomainAlignment"
   },
   {
    "id": "edps-skill-development-process/HierarchyMetadata",
    "model": "edps-skill-development-process/ProcessModeling",
    "name": "Hierarchy Metadata",
    "class": "HierarchyMetadata"
   },
   {
    "id": "edps-skill-development-process/HierarchyValidationReport",
    "model": "edps-skill-development-process/ComplianceValidation",
    "name": "Hierarchy Validation Report",
    "class": "HierarchyValidationReport"
   },
   {
    "id": "edps-skill-development-process/ModelFolder",
    "model": "edps-skill-development-process/DesignVisualization",
    "name": "Model Folder",
    "class": "ModelFolder"
   },
   {
    "id": "edps-skill-development-process/ProjectRecord",
    "model": "edps-skill-development-process",
    "name": "Project Record",
    "class": "ProjectRecord"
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
    "id": "edps-skill-development-process/ChangeIntegration:ImpactReport->ChangeRecord:1",
    "model": "edps-skill-development-process/ChangeIntegration",
    "kind": "association",
    "label": "assesses",
    "source_class": "ImpactReport",
    "target_class": "ChangeRecord",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/ImpactReport",
    "target_entity": "edps-skill-development-process/ChangeRecord",
    "cross_boundary": false,
    "cross_model": false
   },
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
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/ChangeIntegration:ImpactReport->RiskLevel:1",
    "model": "edps-skill-development-process/ChangeIntegration",
    "kind": "association",
    "label": "rated",
    "source_class": "ImpactReport",
    "target_class": "RiskLevel",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/ImpactReport",
    "target_entity": null,
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/ChangeIntegration:IntegrationPlan->DomainConcepts:1",
    "model": "edps-skill-development-process/ChangeIntegration",
    "kind": "association",
    "label": "integrates",
    "source_class": "IntegrationPlan",
    "target_class": "DomainConcepts",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/IntegrationPlan",
    "target_entity": "edps-skill-development-process/DomainConcepts",
    "cross_boundary": false,
    "cross_model": false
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
    "cross_boundary": false,
    "cross_model": false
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
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/ChangeIntegration:ProcessMergePlan->DomainConcepts:1",
    "model": "edps-skill-development-process/ChangeIntegration",
    "kind": "association",
    "label": "places",
    "source_class": "ProcessMergePlan",
    "target_class": "DomainConcepts",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/ProcessMergePlan",
    "target_entity": "edps-skill-development-process/DomainConcepts",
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
    "cross_boundary": true,
    "cross_model": true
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
    "cross_boundary": true,
    "cross_model": true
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
    "id": "edps-skill-development-process/DomainAnalysis:DomainAlignment->DomainConcepts:1",
    "model": "edps-skill-development-process/DomainAnalysis",
    "kind": "association",
    "label": "aligns",
    "source_class": "DomainAlignment",
    "target_class": "DomainConcepts",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/DomainAlignment",
    "target_entity": "edps-skill-development-process/DomainConcepts",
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
    "id": "edps-skill-development-process/ProcessModeling:CollaborationDiagram->DomainConcepts:1",
    "model": "edps-skill-development-process/ProcessModeling",
    "kind": "association",
    "label": "drawn from",
    "source_class": "CollaborationDiagram",
    "target_class": "DomainConcepts",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/CollaborationDiagram",
    "target_entity": "edps-skill-development-process/DomainConcepts",
    "cross_boundary": true,
    "cross_model": true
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
   }
  ],
  "placeholders": [],
  "classes": [
   {
    "class": "ChangeRecord",
    "properties": [
     {
      "name": "changeId",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "changeType",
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
      "name": "affectedRequirements",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "decision",
      "type": "string",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "ImpactReport",
    "properties": [
     {
      "name": "mode",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "riskLevel",
      "type": "RiskLevel",
      "visibility": "public",
      "description": null
     },
     {
      "name": "normalizedRiskLevel",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "criticalFlag",
      "type": "bool",
      "visibility": "public",
      "description": null
     },
     {
      "name": "affectedArtifacts",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "IntegrationPlan",
    "properties": [
     {
      "name": "items",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "conflicts",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "accepted",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "OrgModelUpdatePlan",
    "properties": [
     {
      "name": "topRequirements",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "documentChanges",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "ProcessMergePlan",
    "properties": [
     {
      "name": "newProcesses",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "placements",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "overlaps",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "RiskLevel",
    "properties": [
     {
      "name": "NONE",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "LOW",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "MEDIUM",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "HIGH",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "CRITICAL",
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
    "class": "RiskLevel",
    "process": "edps-skill-development-process",
    "model": "edps-skill-development-process/ChangeIntegration"
   }
  ],
  "warnings": []
 },
 "scene": {
  "format": "process-navigator-level",
  "format_version": "2.0",
  "folder": "01/06",
  "scene": {
   "id": "01/06",
   "name": "Process, Change and Model Integration Boundary",
   "process": "01",
   "level": 2,
   "path": "OrgDocument/orgModel/01/06/collaboration.md",
   "parent": {
    "scene": "01",
    "participant": "ChangeIntegration"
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
     "id": "ChangeIntegration",
     "label": "Process, Change and Model Integration",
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
     "box": "Process, Change and Model Integration",
     "sub_scene": null,
     "figure": "boundary",
     "class": null
    },
    {
     "id": "ChangeRecording",
     "label": "Change Recording",
     "type": "control",
     "box": "Process, Change and Model Integration",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "ImpactAnalysis",
     "label": "Impact Analysis",
     "type": "control",
     "box": "Process, Change and Model Integration",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "ProcessMergePlanning",
     "label": "Process Merge Planning",
     "type": "control",
     "box": "Process, Change and Model Integration",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "TopRequirementsUpdate",
     "label": "Top Requirements Update",
     "type": "control",
     "box": "Process, Change and Model Integration",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "IntegrationPlanning",
     "label": "Integration Planning",
     "type": "control",
     "box": "Process, Change and Model Integration",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "OrgModelUpdate",
     "label": "Org Model Update",
     "type": "control",
     "box": "Process, Change and Model Integration",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "DomainConcepts",
     "label": "Domain Concepts",
     "type": "entity",
     "box": "Process, Change and Model Integration",
     "sub_scene": null,
     "figure": "entity",
     "class": "DomainConcepts"
    },
    {
     "id": "ChangeRecord",
     "label": "Change Record",
     "type": "entity",
     "box": "Process, Change and Model Integration",
     "sub_scene": null,
     "figure": "entity",
     "class": "ChangeRecord"
    },
    {
     "id": "ImpactReport",
     "label": "Impact Report",
     "type": "entity",
     "box": "Process, Change and Model Integration",
     "sub_scene": null,
     "figure": "entity",
     "class": "ImpactReport"
    },
    {
     "id": "ProcessMergePlan",
     "label": "Process Merge Plan",
     "type": "entity",
     "box": "Process, Change and Model Integration",
     "sub_scene": null,
     "figure": "entity",
     "class": "ProcessMergePlan"
    },
    {
     "id": "OrgModelUpdatePlan",
     "label": "Org Model Update Plan",
     "type": "entity",
     "box": "Process, Change and Model Integration",
     "sub_scene": null,
     "figure": "entity",
     "class": "OrgModelUpdatePlan"
    },
    {
     "id": "IntegrationPlan",
     "label": "Integration Plan",
     "type": "entity",
     "box": "Process, Change and Model Integration",
     "sub_scene": null,
     "figure": "entity",
     "class": "IntegrationPlan"
    },
    {
     "id": "OrgModel",
     "label": "Org Model",
     "type": "entity",
     "box": "Process, Change and Model Integration",
     "sub_scene": null,
     "figure": "entity",
     "class": "OrgModel"
    }
   ],
   "boxes": [
    {
     "label": "Process, Change and Model Integration",
     "participants": [
      "AIAssistant",
      "ChangeRecording",
      "ImpactAnalysis",
      "ProcessMergePlanning",
      "TopRequirementsUpdate",
      "IntegrationPlanning",
      "OrgModelUpdate",
      "DomainConcepts",
      "ChangeRecord",
      "ImpactReport",
      "ProcessMergePlan",
      "OrgModelUpdatePlan",
      "IntegrationPlan",
      "OrgModel"
     ]
    }
   ],
   "steps": [
    {
     "from": "Developer",
     "to": "ChangeIntegration",
     "text": "Record a change",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 0,
     "items": []
    },
    {
     "from": "ChangeIntegration",
     "to": "AIAssistant",
     "text": "Record a change",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 1,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "ChangeRecording",
     "text": "Classify and record it",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 2,
     "items": []
    },
    {
     "from": "ChangeRecording",
     "to": "ChangeRecord",
     "text": "Write the change record",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 3,
     "items": [
      {
       "entity": "ChangeRecord",
       "class": "ChangeRecord",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "ImpactAnalysis",
     "text": "Trace the impact",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 4,
     "items": []
    },
    {
     "from": "ImpactAnalysis",
     "to": "OrgModel",
     "text": "Read the affected levels",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 5,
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
     "from": "ImpactAnalysis",
     "to": "ImpactReport",
     "text": "Write risk and affected artifacts",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 6,
     "items": [
      {
       "entity": "ImpactReport",
       "class": "ImpactReport",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "ChangeIntegration",
     "text": "Change and impact ready",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 7,
     "items": [
      {
       "entity": "ChangeRecord",
       "class": "ChangeRecord",
       "role": "carry",
       "written_at": 3
      },
      {
       "entity": "ImpactReport",
       "class": "ImpactReport",
       "role": "carry",
       "written_at": 6
      }
     ]
    },
    {
     "from": "ChangeIntegration",
     "to": "Developer",
     "text": "Change and impact ready",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 8,
     "items": [
      {
       "entity": "ChangeRecord",
       "class": "ChangeRecord",
       "role": "carry",
       "written_at": 3
      },
      {
       "entity": "ImpactReport",
       "class": "ImpactReport",
       "role": "carry",
       "written_at": 6
      }
     ]
    },
    {
     "from": "Developer",
     "to": "ProjectOwner",
     "text": "Ask for a decision",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 9,
     "items": []
    },
    {
     "from": "ProjectOwner",
     "to": "Developer",
     "text": "Accept or reject",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 10,
     "items": []
    },
    {
     "from": "Developer",
     "to": "ChangeIntegration",
     "text": "Record the decision",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 11,
     "items": []
    },
    {
     "from": "ChangeIntegration",
     "to": "AIAssistant",
     "text": "Record the decision",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 12,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "ChangeRecording",
     "text": "Record the decision",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 13,
     "items": []
    },
    {
     "from": "ChangeRecording",
     "to": "ChangeRecord",
     "text": "Record the decision",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 14,
     "items": [
      {
       "entity": "ChangeRecord",
       "class": "ChangeRecord",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "Developer",
     "to": "ChangeIntegration",
     "text": "Integrate the accepted changes",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 15,
     "items": []
    },
    {
     "from": "ChangeIntegration",
     "to": "AIAssistant",
     "text": "Integrate the accepted changes",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 16,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "ProcessMergePlanning",
     "text": "Plan where new processes fit",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 17,
     "items": []
    },
    {
     "from": "ProcessMergePlanning",
     "to": "DomainConcepts",
     "text": "Read new process entities",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 18,
     "items": [
      {
       "entity": "DomainConcepts",
       "class": "DomainConcepts",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "ProcessMergePlanning",
     "to": "ProcessMergePlan",
     "text": "Write the merge plan",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 19,
     "items": [
      {
       "entity": "ProcessMergePlan",
       "class": "ProcessMergePlan",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "TopRequirementsUpdate",
     "text": "Find top-level requirements",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 20,
     "items": []
    },
    {
     "from": "TopRequirementsUpdate",
     "to": "OrgModelUpdatePlan",
     "text": "Write the update plan",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 21,
     "items": [
      {
       "entity": "OrgModelUpdatePlan",
       "class": "OrgModelUpdatePlan",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "IntegrationPlanning",
     "text": "Plan concept integration",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 22,
     "items": []
    },
    {
     "from": "IntegrationPlanning",
     "to": "DomainConcepts",
     "text": "Read alignment and proposals",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 23,
     "items": [
      {
       "entity": "DomainConcepts",
       "class": "DomainConcepts",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "IntegrationPlanning",
     "to": "IntegrationPlan",
     "text": "Write the integration plan",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 24,
     "items": [
      {
       "entity": "IntegrationPlan",
       "class": "IntegrationPlan",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "OrgModelUpdate",
     "text": "Apply the accepted plans",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 25,
     "items": []
    },
    {
     "from": "OrgModelUpdate",
     "to": "IntegrationPlan",
     "text": "Read accepted items",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 26,
     "items": [
      {
       "entity": "IntegrationPlan",
       "class": "IntegrationPlan",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "OrgModelUpdate",
     "to": "OrgModel",
     "text": "Update model documents",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 27,
     "items": [
      {
       "entity": "OrgModel",
       "class": "OrgModel",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "OrgModelUpdate",
     "to": "ChangeRecord",
     "text": "Mark implemented",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 28,
     "items": [
      {
       "entity": "ChangeRecord",
       "class": "ChangeRecord",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "ChangeIntegration",
     "text": "Org model updated",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 29,
     "items": [
      {
       "entity": "ProcessMergePlan",
       "class": "ProcessMergePlan",
       "role": "carry",
       "written_at": 19
      },
      {
       "entity": "OrgModelUpdatePlan",
       "class": "OrgModelUpdatePlan",
       "role": "carry",
       "written_at": 21
      },
      {
       "entity": "IntegrationPlan",
       "class": "IntegrationPlan",
       "role": "carry",
       "written_at": 24
      },
      {
       "entity": "OrgModel",
       "class": "OrgModel",
       "role": "carry",
       "written_at": 27
      },
      {
       "entity": "ChangeRecord",
       "class": "ChangeRecord",
       "role": "carry",
       "written_at": 28
      }
     ]
    },
    {
     "from": "ChangeIntegration",
     "to": "Developer",
     "text": "Org model updated",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 30,
     "items": [
      {
       "entity": "ProcessMergePlan",
       "class": "ProcessMergePlan",
       "role": "carry",
       "written_at": 19
      },
      {
       "entity": "OrgModelUpdatePlan",
       "class": "OrgModelUpdatePlan",
       "role": "carry",
       "written_at": 21
      },
      {
       "entity": "IntegrationPlan",
       "class": "IntegrationPlan",
       "role": "carry",
       "written_at": 24
      },
      {
       "entity": "OrgModel",
       "class": "OrgModel",
       "role": "carry",
       "written_at": 27
      },
      {
       "entity": "ChangeRecord",
       "class": "ChangeRecord",
       "role": "carry",
       "written_at": 28
      }
     ]
    }
   ],
   "blocks": [],
   "documents": {
    "flow": {
     "path": "OrgDocument/orgModel/01/06/process.md",
     "text": "<!-- Identifier: P-06 -->\n\n# 06 - Process, Change and Model Integration Boundary — Process Flow\n\n**Hierarchy Level**: 1\n\n```mermaid\nflowchart TD\n    A[Change described or project analysed] --> S1[1. Record the change]\n    S1 --> S2[2. Analyse the impact]\n    S2 --> Q1{Owner accepts?}\n    Q1 -->|No| R[Change rejected and recorded]\n    Q1 -->|Yes| S3[3. Plan where new processes fit]\n    S3 --> S4[4. Find top requirements and plan updates]\n    S4 --> S5[5. Plan concept integration]\n    S5 --> S6[6. Apply to the org model]\n    S6 --> Z[Models updated; metadata refreshed next]\n```\n\n## Process Description\n\n### 1. Record the change\nClassify the change, link the affected requirements and record it as Proposed.\n\n**Skill**: edps-change-management. **Test cases**: [tc-change-001](test-cases/tc-change-001.md)\n\n### 2. Analyse the impact\nTrace the change up and down the hierarchy and give it a risk level; the Project Owner then accepts or rejects it, and the decision is recorded on the change.\n\n**Skill**: edps-change-impact-analysis. **Test cases**: [tc-impact-001](test-cases/tc-impact-001.md), [tc-impact-002](test-cases/tc-impact-002.md), [tc-impact-003](test-cases/tc-impact-003.md)\n\n### 3. Plan where new processes fit\nFind the least-overlapping place for each new process in the existing models.\n\n**Skill**: edps-process-merge. **Test cases**: [tc-procmerge-001](test-cases/tc-procmerge-001.md)\n\n### 4. Find top requirements and plan updates\nFind the top-level requirements and propose which model documents they change.\n\n**Skill**: edps-process-findtopandupdate. **Test cases**: [tc-topreq-001](test-cases/tc-topreq-001.md)\n\n### 5. Plan concept integration\nDecide for each new or aligned concept where it goes in the models.\n\n**Skill**: edps-model-integration. **Test cases**: [tc-integration-001](test-cases/tc-integration-001.md)\n\n### 6. Apply to the org model\nApply the accepted plans to the model documents and mark the changes implemented.\n\n**Skill**: edps-orgmodel-update. **Test cases**: [tc-orgupdate-001](test-cases/tc-orgupdate-001.md)\n"
    },
    "domain_model": {
     "path": "OrgDocument/orgModel/01/06/domain-model.md",
     "text": "<!-- Identifier: D-06 -->\n\n# 06 - Process, Change and Model Integration Boundary — Domain Model\n\n**Hierarchy Level**: 1\n\nDomainConcepts and OrgModel are organization master data, defined in [the organization's domain model](../../domain-model.md) and referenced here by name. ChangeRecord replaces model 01's ChangeManagementProcess and ImpactReport its ChangeImpactAnalyzer skill class (DD-002); RiskLevel is kept.\n\n## Domain Class Diagram\n\n```mermaid\nclassDiagram\n    class DomainConcepts:::entity\n    class OrgModel:::entity\n    class ChangeRecord:::entity {\n        +changeId: string\n        +changeType: string\n        +status: string\n        +affectedRequirements: list\n        +decision: string\n    }\n    class ImpactReport:::entity {\n        +mode: string\n        +riskLevel: RiskLevel\n        +normalizedRiskLevel: string\n        +criticalFlag: bool\n        +affectedArtifacts: list\n    }\n    class ProcessMergePlan:::entity {\n        +newProcesses: list\n        +placements: list\n        +overlaps: list\n    }\n    class OrgModelUpdatePlan:::entity {\n        +topRequirements: list\n        +documentChanges: list\n    }\n    class IntegrationPlan:::entity {\n        +items: list\n        +conflicts: list\n        +accepted: list\n    }\n    class RiskLevel:::enum {\n        <<enumeration>>\n        NONE\n        LOW\n        MEDIUM\n        HIGH\n        CRITICAL\n    }\n    ImpactReport --> OrgModel : traces through\n    ProcessMergePlan --> DomainConcepts : places\n    IntegrationPlan --> DomainConcepts : integrates\n    IntegrationPlan --> OrgModel : targets\n    OrgModelUpdatePlan --> OrgModel : changes\n    ImpactReport --> ChangeRecord : assesses\n    ImpactReport --> RiskLevel : rated\n\n    classDef actor fill:#e1f5fe\n    classDef entity fill:#f3e5f5\n    classDef enum fill:#fff3e0\n    classDef ai fill:#e8f5e8\n```\n\n## Entities\n\n| Class | What it is | Defined | Owner |\n|---|---|---|---|\n| ChangeRecord | A recorded change | here | ChangeRecording |\n| ImpactReport | A change's traced impact | here | ImpactAnalysis |\n| ProcessMergePlan | Where new processes fit | here | ProcessMergePlanning |\n| OrgModelUpdatePlan | Model changes for top requirements | here | TopRequirementsUpdate |\n| IntegrationPlan | Where concepts go in the models | here | IntegrationPlanning |\n| RiskLevel | Impact severity (kept from model 01) | here | ImpactReport |\n\n## Lifecycles\n\n### ChangeRecord\n\n```mermaid\nstateDiagram-v2\n    [*] --> Proposed : Write the change record\n    Proposed --> Approved : Record the decision\n    Proposed --> Rejected : Record the decision\n    Approved --> Implemented : Mark implemented\n    Implemented --> Verified : (the updated model is checked)\n    Verified --> [*]\n    Rejected --> [*]\n```\n\n## Relationships to Other Models\n\n- IntegrationPlan **integrates** DomainConcepts ([the organization's domain model](../../domain-model.md)), which [03 Domain Analysis](../03/main.md) writes.\n- ImpactReport and IntegrationPlan **target** OrgModel ([the organization's domain model](../../domain-model.md)).\n- Feedback items from [05/03](../05/03/main.md) become ChangeRecords here.\n\n## Business Rules\n\n1. Only `edps-orgmodel-update` writes to `OrgDocument/orgModel`; the other skills plan.\n2. No change is applied before the Project Owner accepts it.\n3. Impact analysis runs in what-if mode before any repair.\n4. A CRITICAL risk sets the critical flag and is reported as HIGH for edps-change-management.\n5. Every change record keeps its id; a rejected change stays recorded.\n"
    }
   }
  },
  "processes": [],
  "shared": [
   "DomainConcepts",
   "OrgModel"
  ],
  "warnings": []
 }
};
