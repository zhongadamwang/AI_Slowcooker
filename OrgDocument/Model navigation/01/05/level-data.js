/* Model navigation level data for 01/05: its map and scene data. Written by the build. */
((window.ModelNavigation = window.ModelNavigation || {}).levels = window.ModelNavigation.levels || {})["01/05"] = {
 "folder": "01/05",
 "map": {
  "format": "org-model-map-level",
  "format_version": "3.0",
  "folder": "01/05",
  "model": {
   "id": "edps-skill-development-process/DesignVisualization",
   "name": "Design and Visualization Boundary",
   "process": "edps-skill-development-process",
   "level": 2,
   "parent": "edps-skill-development-process",
   "children": [
    "edps-skill-development-process/ProcessModeling",
    "edps-skill-development-process/UseCaseUIModeling",
    "edps-skill-development-process/UIPrototyping"
   ],
   "boundary": "edps-skill-development-process#EDPS Skill Development",
   "diagram": "OrgDocument/orgModel/01/05/collaboration.md",
   "domain_model": "OrgDocument/orgModel/01/05/domain-model.md",
   "boundaries": [
    "edps-skill-development-process/DesignVisualization#Design and Visualization"
   ],
   "entities": [
    "edps-skill-development-process/ModelFolder",
    "edps-skill-development-process/UIModel",
    "edps-skill-development-process/RequirementsSet",
    "edps-skill-development-process/DomainConcepts",
    "edps-skill-development-process/OrgModel"
   ],
   "placeholders": [],
   "linked_models": [
    "01",
    "01/02",
    "01/03",
    "01/05/01",
    "01/05/02",
    "01/05/03",
    "01/06",
    "01/07"
   ],
   "child_boundaries": {
    "edps-skill-development-process/ProcessModeling": "edps-skill-development-process/DesignVisualization#Design and Visualization",
    "edps-skill-development-process/UseCaseUIModeling": "edps-skill-development-process/DesignVisualization#Design and Visualization",
    "edps-skill-development-process/UIPrototyping": "edps-skill-development-process/DesignVisualization#Design and Visualization"
   }
  },
  "boundaries": [
   {
    "id": "edps-skill-development-process/DesignVisualization#Design and Visualization",
    "model": "edps-skill-development-process/DesignVisualization",
    "label": "Design and Visualization",
    "color": null,
    "entities": [
     "edps-skill-development-process/ModelFolder",
     "edps-skill-development-process/UIModel",
     "edps-skill-development-process/RequirementsSet",
     "edps-skill-development-process/DomainConcepts",
     "edps-skill-development-process/OrgModel"
    ],
    "participant_count": 5
   }
  ],
  "entities": [
   {
    "id": "edps-skill-development-process/ModelFolder",
    "model": "edps-skill-development-process/DesignVisualization",
    "boundary": "edps-skill-development-process/DesignVisualization#Design and Visualization",
    "name": "Model Folder",
    "participant": "ModelFolder",
    "class": "ModelFolder",
    "class_source": "OrgDocument/orgModel/01/05/domain-model.md",
    "properties": [
     {
      "name": "number",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "boundaryType",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "level",
      "type": "int",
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
      "name": "documents",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "ProcessModeling",
    "placed_under": "edps-skill-development-process/ProcessModeling",
    "home": null
   },
   {
    "id": "edps-skill-development-process/UIModel",
    "model": "edps-skill-development-process/DesignVisualization",
    "boundary": "edps-skill-development-process/DesignVisualization#Design and Visualization",
    "name": "UI Model",
    "participant": "UIModel",
    "class": "UIModel",
    "class_source": "OrgDocument/orgModel/01/05/domain-model.md",
    "properties": [
     {
      "name": "model_id",
      "type": "String",
      "visibility": "public",
      "description": null
     },
     {
      "name": "entries",
      "type": "UIModelEntry[]",
      "visibility": "public",
      "description": null
     },
     {
      "name": "model_type",
      "type": "String",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "UseCaseUIModeling",
    "placed_under": "edps-skill-development-process/UseCaseUIModeling",
    "home": null
   },
   {
    "id": "edps-skill-development-process/RequirementsSet",
    "model": "edps-skill-development-process/DesignVisualization",
    "boundary": "edps-skill-development-process/DesignVisualization#Design and Visualization",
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
    "id": "edps-skill-development-process/DomainConcepts",
    "model": "edps-skill-development-process/DesignVisualization",
    "boundary": "edps-skill-development-process/DesignVisualization#Design and Visualization",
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
    "model": "edps-skill-development-process/DesignVisualization",
    "boundary": "edps-skill-development-process/DesignVisualization#Design and Visualization",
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
    "id": "edps-skill-development-process/AlignmentReport",
    "model": "edps-skill-development-process/UseCaseUIModeling",
    "name": "Alignment Report",
    "class": "AlignmentReport"
   },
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
    "id": "edps-skill-development-process/MigrationReport",
    "model": "edps-skill-development-process/ProcessModeling",
    "name": "Migration Report",
    "class": "MigrationReport"
   },
   {
    "id": "edps-skill-development-process/OrgModelUpdatePlan",
    "model": "edps-skill-development-process/ChangeIntegration",
    "name": "Org Model Update Plan",
    "class": "OrgModelUpdatePlan"
   },
   {
    "id": "edps-skill-development-process/ProcessMergePlan",
    "model": "edps-skill-development-process/ChangeIntegration",
    "name": "Process Merge Plan",
    "class": "ProcessMergePlan"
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
    "cross_boundary": true,
    "cross_model": true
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
    "cross_boundary": true,
    "cross_model": true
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
    "cross_boundary": false,
    "cross_model": false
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
    "cross_boundary": false,
    "cross_model": false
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
    "class": "ModelFolder",
    "properties": [
     {
      "name": "number",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "boundaryType",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "level",
      "type": "int",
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
      "name": "documents",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "UIModel",
    "properties": [
     {
      "name": "model_id",
      "type": "String",
      "visibility": "public",
      "description": null
     },
     {
      "name": "entries",
      "type": "UIModelEntry[]",
      "visibility": "public",
      "description": null
     },
     {
      "name": "model_type",
      "type": "String",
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
  "folder": "01/05",
  "scene": {
   "id": "01/05",
   "name": "Design and Visualization Boundary",
   "process": "01",
   "level": 2,
   "path": "OrgDocument/orgModel/01/05/collaboration.md",
   "parent": {
    "scene": "01",
    "participant": "DesignVisualization"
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
     "id": "DesignVisualization",
     "label": "Design and Visualization",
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
     "box": "Design and Visualization",
     "sub_scene": null,
     "figure": "boundary",
     "class": null
    },
    {
     "id": "ProcessModeling",
     "label": "Process Modeling and Hierarchy",
     "type": "control",
     "box": "Design and Visualization",
     "sub_scene": "01/05/01",
     "figure": "control",
     "class": null
    },
    {
     "id": "UseCaseUIModeling",
     "label": "Use-Case and UI Models",
     "type": "control",
     "box": "Design and Visualization",
     "sub_scene": "01/05/02",
     "figure": "control",
     "class": null
    },
    {
     "id": "UIPrototyping",
     "label": "UI Prototyping",
     "type": "control",
     "box": "Design and Visualization",
     "sub_scene": "01/05/03",
     "figure": "control",
     "class": null
    },
    {
     "id": "RequirementsSet",
     "label": "Requirements Set",
     "type": "entity",
     "box": "Design and Visualization",
     "sub_scene": null,
     "figure": "entity",
     "class": "RequirementsSet"
    },
    {
     "id": "DomainConcepts",
     "label": "Domain Concepts",
     "type": "entity",
     "box": "Design and Visualization",
     "sub_scene": null,
     "figure": "entity",
     "class": "DomainConcepts"
    },
    {
     "id": "OrgModel",
     "label": "Org Model",
     "type": "entity",
     "box": "Design and Visualization",
     "sub_scene": null,
     "figure": "entity",
     "class": "OrgModel"
    },
    {
     "id": "ModelFolder",
     "label": "Model Folder",
     "type": "entity",
     "box": "Design and Visualization",
     "sub_scene": null,
     "figure": "entity",
     "class": "ModelFolder"
    },
    {
     "id": "UIModel",
     "label": "UI Model",
     "type": "entity",
     "box": "Design and Visualization",
     "sub_scene": null,
     "figure": "entity",
     "class": "UIModel"
    }
   ],
   "boxes": [
    {
     "label": "Design and Visualization",
     "participants": [
      "AIAssistant",
      "ProcessModeling",
      "UseCaseUIModeling",
      "UIPrototyping",
      "RequirementsSet",
      "DomainConcepts",
      "OrgModel",
      "ModelFolder",
      "UIModel"
     ]
    }
   ],
   "steps": [
    {
     "from": "Developer",
     "to": "DesignVisualization",
     "text": "Design the work for this task",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 0,
     "items": []
    },
    {
     "from": "DesignVisualization",
     "to": "AIAssistant",
     "text": "Design the work for this task",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 1,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "ProcessModeling",
     "text": "Model the processes",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 2,
     "items": []
    },
    {
     "from": "ProcessModeling",
     "to": "DomainConcepts",
     "text": "Read the concepts",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 3,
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
     "from": "ProcessModeling",
     "to": "ModelFolder",
     "text": "Write model folders and diagrams",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 4,
     "items": [
      {
       "entity": "ModelFolder",
       "class": "ModelFolder",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "ProcessModeling",
     "to": "OrgModel",
     "text": "Refresh metadata and build the map",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 5,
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
     "from": "AIAssistant",
     "to": "UseCaseUIModeling",
     "text": "Model use cases and UI per boundary",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 6,
     "items": []
    },
    {
     "from": "UseCaseUIModeling",
     "to": "RequirementsSet",
     "text": "Read the requirements",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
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
     "from": "UseCaseUIModeling",
     "to": "ModelFolder",
     "text": "Write use-case models",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 8,
     "items": [
      {
       "entity": "ModelFolder",
       "class": "ModelFolder",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "UseCaseUIModeling",
     "to": "UIModel",
     "text": "Write UI models",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 9,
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
     "to": "UIPrototyping",
     "text": "Build the prototype",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 10,
     "items": []
    },
    {
     "from": "UIPrototyping",
     "to": "UIModel",
     "text": "Read the UI model",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 11,
     "items": [
      {
       "entity": "UIModel",
       "class": "UIModel",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "DesignVisualization",
     "text": "Prototype ready",
     "arrow": "-->>",
     "kind": "reply",
     "block": "b1",
     "branch": 0,
     "n": 12,
     "items": [
      {
       "entity": "ModelFolder",
       "class": "ModelFolder",
       "role": "carry",
       "written_at": 4
      },
      {
       "entity": "OrgModel",
       "class": "OrgModel",
       "role": "carry",
       "written_at": 5
      },
      {
       "entity": "UIModel",
       "class": "UIModel",
       "role": "carry",
       "written_at": 9
      }
     ]
    },
    {
     "from": "DesignVisualization",
     "to": "Developer",
     "text": "Prototype ready",
     "arrow": "-->>",
     "kind": "reply",
     "block": "b1",
     "branch": 0,
     "n": 13,
     "items": [
      {
       "entity": "ModelFolder",
       "class": "ModelFolder",
       "role": "carry",
       "written_at": 4
      },
      {
       "entity": "OrgModel",
       "class": "OrgModel",
       "role": "carry",
       "written_at": 5
      },
      {
       "entity": "UIModel",
       "class": "UIModel",
       "role": "carry",
       "written_at": 9
      }
     ]
    },
    {
     "from": "Developer",
     "to": "ProjectOwner",
     "text": "Walk through the prototype",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 14,
     "items": []
    },
    {
     "from": "ProjectOwner",
     "to": "Developer",
     "text": "Feedback",
     "arrow": "-->>",
     "kind": "reply",
     "block": "b1",
     "branch": 0,
     "n": 15,
     "items": []
    },
    {
     "from": "Developer",
     "to": "DesignVisualization",
     "text": "Record the feedback",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 16,
     "items": []
    },
    {
     "from": "DesignVisualization",
     "to": "AIAssistant",
     "text": "Record the feedback",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 17,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "UIPrototyping",
     "text": "Log and route the feedback",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 18,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "DesignVisualization",
     "text": "Design ready",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 19,
     "items": []
    },
    {
     "from": "DesignVisualization",
     "to": "Developer",
     "text": "Design ready",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 20,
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
       "label": "Software boundary with a UI model",
       "first": 10,
       "last": 18
      }
     ]
    }
   ],
   "documents": {
    "flow": {
     "path": "OrgDocument/orgModel/01/05/process.md",
     "text": "<!-- Identifier: P-05 -->\n\n# 05 - Design and Visualization Boundary — Process Flow\n\n**Hierarchy Level**: 1\n\n```mermaid\nflowchart TD\n    A[Requirements and concepts ready] --> S1[1. Model the processes]\n    S1 --> S2[2. Model use cases and UI per boundary]\n    S2 --> Q1{Software boundary with a UI model?}\n    Q1 -->|Yes| S3[3. Prototype and review the screens]\n    S3 --> S4\n    Q1 -->|No| S4[4. Build the org model map]\n    S4 --> Z[Design ready]\n```\n\n## Process Description\n\n### 1. Model the processes\nDraw the diagrams, decompose and document the models ([05/01](01/main.md)).\n\n**Skill**: child 05/01. **Test cases**: [tc-design-001](test-cases/tc-design-001.md)\n\n### 2. Model use cases and UI per boundary\nWrite and align each boundary's use-case and UI models ([05/02](02/main.md)).\n\n**Skill**: child 05/02. **Test cases**: [tc-design-002](test-cases/tc-design-002.md)\n\n### 3. Prototype and review the screens\nBuild the clickable prototype and capture the owner's feedback ([05/03](03/main.md)).\n\n**Skill**: child 05/03. **Test cases**: [tc-design-003](test-cases/tc-design-003.md)\n\n### 4. Build the org model map\nRefresh the metadata and rebuild the map to show the result ([05/01](01/main.md)).\n\n**Skill**: child 05/01. **Test cases**: [tc-design-004](test-cases/tc-design-004.md)\n"
    },
    "domain_model": {
     "path": "OrgDocument/orgModel/01/05/domain-model.md",
     "text": "<!-- Identifier: D-05 -->\n\n# 05 - Design and Visualization Boundary — Domain Model\n\n**Hierarchy Level**: 1\n\nThe artifacts this stage reads and writes. RequirementsSet, DomainConcepts and OrgModel are organization master data, defined in [the organization's domain model](../../domain-model.md) and referenced here by name. ModelFolder and UIModel are defined here because more than one child uses them. The other artifacts are defined in the children.\n\n## Domain Class Diagram\n\n```mermaid\nclassDiagram\n    class RequirementsSet:::entity\n    class DomainConcepts:::entity\n    class OrgModel:::entity\n    class ModelFolder:::entity {\n        +number: string\n        +boundaryType: string\n        +level: int\n        +name: string\n        +documents: list\n    }\n    class UIModel:::entity {\n        +model_id: String\n        +entries: UIModelEntry[]\n        +model_type: String\n    }\n    class UIPrototype:::entity\n    class CollaborationDiagram:::entity\n    class ProcessNode:::entity\n    class MigrationReport:::entity\n    class UseCaseModel:::entity\n    class UIModelEntry:::entity\n    class AlignmentReport:::entity\n    class ScreenInventory:::entity\n    OrgModel \"1\" *-- \"1..*\" ModelFolder : folders\n    ModelFolder \"1\" *-- \"0..1\" UIModel : holds, software only\n    UIPrototype --> UIModel : prototypes\n    ModelFolder \"1\" *-- \"1\" CollaborationDiagram : holds\n    ModelFolder \"1\" *-- \"0..*\" ModelFolder : sub-models\n    ProcessNode --> ModelFolder : decomposed into\n    MigrationReport --> ModelFolder : renames\n    ModelFolder \"1\" *-- \"0..1\" UseCaseModel : holds\n    UIModel \"1\" *-- \"1..*\" UIModelEntry : entries\n    AlignmentReport --> ModelFolder : checks\n    ScreenInventory --> UIModel : derived from\n\n    classDef actor fill:#e1f5fe\n    classDef entity fill:#f3e5f5\n    classDef enum fill:#fff3e0\n    classDef ai fill:#e8f5e8\n```\n\n## Entities\n\n| Class | What it is | Defined | Owner |\n|---|---|---|---|\n| ModelFolder | A numbered model folder, written in 05/01 and read in 05/02 | here | ProcessModeling |\n| UIModel | A boundary's UI model, written in 05/02 and read in 05/03 | here; the skills' authority is [model 02](../../02/domain-model.md) (DD-001) | UseCaseUIModeling |\n\n## Exposed from Sub-Domains\n\nClasses defined in a sub-domain, shown here because a relationship crosses that sub-domain's boundary.\n\n| Class | Home | Exposed because |\n|---|---|---|\n| AlignmentReport | [02 - Use-Case and UI Models Boundary](02/domain-model.md) | Relates to ModelFolder |\n| CollaborationDiagram | [01 - Process Modeling and Hierarchy Boundary](01/domain-model.md) | Relates to ModelFolder |\n| MigrationReport | [01 - Process Modeling and Hierarchy Boundary](01/domain-model.md) | Relates to ModelFolder |\n| ProcessNode | [01 - Process Modeling and Hierarchy Boundary](01/domain-model.md) | Relates to ModelFolder |\n| UIPrototype | [03 - UI Prototyping Boundary](03/domain-model.md) | Relates to UIModel |\n| UseCaseModel | [02 - Use-Case and UI Models Boundary](02/domain-model.md) | Relates to ModelFolder |\n\n## Lifecycles\n\n### ModelFolder\n\n```mermaid\nstateDiagram-v2\n    [*] --> Stubbed : Create the numbered folder and stubs / Write model folders and diagrams\n    Stubbed --> Documented : Replace the stubs\n    Documented --> [*]\n```\n\n**Changes without a state change**: Rename folders and rewrite links / Write use-case models\n\n## Relationships to Other Models\n\n- DomainConcepts **is extracted from** RequirementsSet ([the organization's domain model](../../domain-model.md)).\n- The children's artifacts (CollaborationDiagram, UseCaseModel, UIModel, ScreenInventory and others) are parts of OrgModel or UIPrototype.\n- The UI model classes are defined in [model 02](../../02/domain-model.md) (DD-001).\n\n## Business Rules\n\n1. Process models come before boundary models, and boundary models before prototypes.\n2. Only a software boundary with an aligned UI model is prototyped.\n3. The org model map is rebuilt after models change.\n"
    }
   }
  },
  "processes": [],
  "shared": [
   "DomainConcepts",
   "OrgModel",
   "RequirementsSet"
  ],
  "warnings": []
 }
};
