/* Model navigation level data for 01/05/01: its map and scene data. Written by the build. */
((window.ModelNavigation = window.ModelNavigation || {}).levels = window.ModelNavigation.levels || {})["01/05/01"] = {
 "folder": "01/05/01",
 "map": {
  "format": "org-model-map-level",
  "format_version": "3.0",
  "folder": "01/05/01",
  "model": {
   "id": "edps-skill-development-process/ProcessModeling",
   "name": "Process Modeling and Hierarchy Boundary",
   "process": "edps-skill-development-process",
   "level": 3,
   "parent": "edps-skill-development-process/DesignVisualization",
   "children": [],
   "boundary": "edps-skill-development-process/DesignVisualization#Design and Visualization",
   "diagram": "OrgDocument/orgModel/01/05/01/collaboration.md",
   "domain_model": "OrgDocument/orgModel/01/05/01/domain-model.md",
   "boundaries": [
    "edps-skill-development-process/ProcessModeling#Process Modeling"
   ],
   "entities": [
    "edps-skill-development-process/CollaborationDiagram",
    "edps-skill-development-process/BoundaryValidationReport",
    "edps-skill-development-process/HierarchyMetadata",
    "edps-skill-development-process/MigrationReport",
    "edps-skill-development-process/OrgModelMapPage",
    "edps-skill-development-process/DomainConcepts",
    "edps-skill-development-process/ModelFolder"
   ],
   "placeholders": [],
   "linked_models": [
    "01",
    "01/03",
    "01/05",
    "01/05/02",
    "01/06"
   ],
   "child_boundaries": {}
  },
  "boundaries": [
   {
    "id": "edps-skill-development-process/ProcessModeling#Process Modeling",
    "model": "edps-skill-development-process/ProcessModeling",
    "label": "Process Modeling",
    "color": null,
    "entities": [
     "edps-skill-development-process/CollaborationDiagram",
     "edps-skill-development-process/BoundaryValidationReport",
     "edps-skill-development-process/HierarchyMetadata",
     "edps-skill-development-process/MigrationReport",
     "edps-skill-development-process/OrgModelMapPage",
     "edps-skill-development-process/DomainConcepts",
     "edps-skill-development-process/ModelFolder"
    ],
    "participant_count": 10
   }
  ],
  "entities": [
   {
    "id": "edps-skill-development-process/CollaborationDiagram",
    "model": "edps-skill-development-process/ProcessModeling",
    "boundary": "edps-skill-development-process/ProcessModeling#Process Modeling",
    "name": "Collaboration Diagram",
    "participant": "CollaborationDiagram",
    "class": "CollaborationDiagram",
    "class_source": "OrgDocument/orgModel/01/05/01/domain-model.md",
    "properties": [
     {
      "name": "path",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "participants",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "boxBoundaries",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "messages",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "decompositions",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "DiagramGeneration",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/BoundaryValidationReport",
    "model": "edps-skill-development-process/ProcessModeling",
    "boundary": "edps-skill-development-process/ProcessModeling#Process Modeling",
    "name": "Boundary Validation Report",
    "participant": "BoundaryValidationReport",
    "class": "BoundaryValidationReport",
    "class_source": "OrgDocument/orgModel/01/05/01/domain-model.md",
    "properties": [
     {
      "name": "overallStatus",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "mode",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "ruleResults",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "DiagramGeneration",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/HierarchyMetadata",
    "model": "edps-skill-development-process/ProcessModeling",
    "boundary": "edps-skill-development-process/ProcessModeling#Process Modeling",
    "name": "Hierarchy Metadata",
    "participant": "HierarchyMetadata",
    "class": "HierarchyMetadata",
    "class_source": "OrgDocument/orgModel/domain-model.md",
    "properties": [],
    "operations": [],
    "owner": "Organization",
    "placed_under": null,
    "home": ""
   },
   {
    "id": "edps-skill-development-process/MigrationReport",
    "model": "edps-skill-development-process/ProcessModeling",
    "boundary": "edps-skill-development-process/ProcessModeling#Process Modeling",
    "name": "Migration Report",
    "participant": "MigrationReport",
    "class": "MigrationReport",
    "class_source": "OrgDocument/orgModel/01/05/01/domain-model.md",
    "properties": [
     {
      "name": "mode",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "renames",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "rewrittenLinks",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "MigrationTools",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/OrgModelMapPage",
    "model": "edps-skill-development-process/ProcessModeling",
    "boundary": "edps-skill-development-process/ProcessModeling#Process Modeling",
    "name": "Org Model Map Page",
    "participant": "OrgModelMapPage",
    "class": "OrgModelMapPage",
    "class_source": "OrgDocument/orgModel/domain-model.md",
    "properties": [],
    "operations": [],
    "owner": "Organization",
    "placed_under": null,
    "home": ""
   },
   {
    "id": "edps-skill-development-process/DomainConcepts",
    "model": "edps-skill-development-process/ProcessModeling",
    "boundary": "edps-skill-development-process/ProcessModeling#Process Modeling",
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
    "id": "edps-skill-development-process/ModelFolder",
    "model": "edps-skill-development-process/ProcessModeling",
    "boundary": "edps-skill-development-process/ProcessModeling#Process Modeling",
    "name": "Model Folder",
    "participant": "ModelFolder",
    "class": "ModelFolder",
    "class_source": "OrgDocument/orgModel/01/05/domain-model.md",
    "properties": [],
    "operations": [],
    "owner": "ProcessModeling",
    "placed_under": null,
    "home": "01/05"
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
    "id": "edps-skill-development-process/DomainAlignment",
    "model": "edps-skill-development-process/DomainAnalysis",
    "name": "Domain Alignment",
    "class": "DomainAlignment"
   },
   {
    "id": "edps-skill-development-process/IntegrationPlan",
    "model": "edps-skill-development-process/ChangeIntegration",
    "name": "Integration Plan",
    "class": "IntegrationPlan"
   },
   {
    "id": "edps-skill-development-process/OrgModel",
    "model": "edps-skill-development-process",
    "name": "Org Model",
    "class": "OrgModel"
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
    "id": "edps-skill-development-process/RequirementsSet",
    "model": "edps-skill-development-process",
    "name": "Requirements Set",
    "class": "RequirementsSet"
   },
   {
    "id": "edps-skill-development-process/UIModel",
    "model": "edps-skill-development-process/DesignVisualization",
    "name": "UI Model",
    "class": "UIModel"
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
    "cross_boundary": false,
    "cross_model": false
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
    "cross_boundary": false,
    "cross_model": false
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
    "cross_boundary": true,
    "cross_model": true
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
    "id": "edps-skill-development-process/ProcessModeling:BoundaryValidationReport->CollaborationDiagram:1",
    "model": "edps-skill-development-process/ProcessModeling",
    "kind": "association",
    "label": "checks",
    "source_class": "BoundaryValidationReport",
    "target_class": "CollaborationDiagram",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/BoundaryValidationReport",
    "target_entity": "edps-skill-development-process/CollaborationDiagram",
    "cross_boundary": false,
    "cross_model": false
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
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/ProcessModeling:HierarchyMetadata->ProcessNode:1",
    "model": "edps-skill-development-process/ProcessModeling",
    "kind": "composition",
    "label": "nodes",
    "source_class": "HierarchyMetadata",
    "target_class": "ProcessNode",
    "source_cardinality": "1",
    "target_cardinality": "1..*",
    "source_entity": "edps-skill-development-process/HierarchyMetadata",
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
    "cross_boundary": true,
    "cross_model": true
   },
   {
    "id": "organisation:OrgModelMapPage->HierarchyMetadata:1@edps-skill-development-process",
    "model": "organisation",
    "kind": "association",
    "label": "built from",
    "source_class": "OrgModelMapPage",
    "target_class": "HierarchyMetadata",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/OrgModelMapPage",
    "target_entity": "edps-skill-development-process/HierarchyMetadata",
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
    "class": "BoundaryValidationReport",
    "properties": [
     {
      "name": "overallStatus",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "mode",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "ruleResults",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "CollaborationDiagram",
    "properties": [
     {
      "name": "path",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "participants",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "boxBoundaries",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "messages",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "decompositions",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "MigrationReport",
    "properties": [
     {
      "name": "mode",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "renames",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "rewrittenLinks",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "ParticipantStereotype",
    "properties": [
     {
      "name": "ACTOR",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "BOUNDARY",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "CONTROL",
      "type": null,
      "visibility": "public",
      "description": null
     },
     {
      "name": "ENTITY",
      "type": null,
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "ProcessNode",
    "properties": [
     {
      "name": "nodeId",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "label",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "type",
      "type": "ParticipantStereotype",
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
      "name": "folder",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "complexityMetrics",
      "type": "object",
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
   }
  ],
  "warnings": []
 },
 "scene": {
  "format": "process-navigator-level",
  "format_version": "2.0",
  "folder": "01/05/01",
  "scene": {
   "id": "01/05/01",
   "name": "Process Modeling and Hierarchy Boundary",
   "process": "01",
   "level": 3,
   "path": "OrgDocument/orgModel/01/05/01/collaboration.md",
   "parent": {
    "scene": "01/05",
    "participant": "ProcessModeling"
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
     "id": "ProcessModeling",
     "label": "Process Modeling and Hierarchy",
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
     "box": "Process Modeling",
     "sub_scene": null,
     "figure": "boundary",
     "class": null
    },
    {
     "id": "DiagramGeneration",
     "label": "Diagram Generation",
     "type": "control",
     "box": "Process Modeling",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "HierarchyManagement",
     "label": "Hierarchy Management",
     "type": "control",
     "box": "Process Modeling",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "DocumentationAutomation",
     "label": "Documentation Automation",
     "type": "control",
     "box": "Process Modeling",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "MigrationTools",
     "label": "Migration Tools",
     "type": "control",
     "box": "Process Modeling",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "OrgModelMapBuild",
     "label": "Org Model Map Build",
     "type": "control",
     "box": "Process Modeling",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "DomainConcepts",
     "label": "Domain Concepts",
     "type": "entity",
     "box": "Process Modeling",
     "sub_scene": null,
     "figure": "entity",
     "class": "DomainConcepts"
    },
    {
     "id": "CollaborationDiagram",
     "label": "Collaboration Diagram",
     "type": "entity",
     "box": "Process Modeling",
     "sub_scene": null,
     "figure": "entity",
     "class": "CollaborationDiagram"
    },
    {
     "id": "BoundaryValidationReport",
     "label": "Boundary Validation Report",
     "type": "entity",
     "box": "Process Modeling",
     "sub_scene": null,
     "figure": "entity",
     "class": "BoundaryValidationReport"
    },
    {
     "id": "ModelFolder",
     "label": "Model Folder",
     "type": "entity",
     "box": "Process Modeling",
     "sub_scene": null,
     "figure": "entity",
     "class": "ModelFolder"
    },
    {
     "id": "HierarchyMetadata",
     "label": "Hierarchy Metadata",
     "type": "entity",
     "box": "Process Modeling",
     "sub_scene": null,
     "figure": "entity",
     "class": "HierarchyMetadata"
    },
    {
     "id": "MigrationReport",
     "label": "Migration Report",
     "type": "entity",
     "box": "Process Modeling",
     "sub_scene": null,
     "figure": "entity",
     "class": "MigrationReport"
    },
    {
     "id": "OrgModelMapPage",
     "label": "Org Model Map Page",
     "type": "entity",
     "box": "Process Modeling",
     "sub_scene": null,
     "figure": "entity",
     "class": "OrgModelMapPage"
    }
   ],
   "boxes": [
    {
     "label": "Process Modeling",
     "participants": [
      "AIAssistant",
      "DiagramGeneration",
      "HierarchyManagement",
      "DocumentationAutomation",
      "MigrationTools",
      "OrgModelMapBuild",
      "DomainConcepts",
      "CollaborationDiagram",
      "BoundaryValidationReport",
      "ModelFolder",
      "HierarchyMetadata",
      "MigrationReport",
      "OrgModelMapPage"
     ]
    }
   ],
   "steps": [
    {
     "from": "Developer",
     "to": "ProcessModeling",
     "text": "Model the processes for this project",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 0,
     "items": []
    },
    {
     "from": "ProcessModeling",
     "to": "AIAssistant",
     "text": "Model the processes for this project",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 1,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "DiagramGeneration",
     "text": "Generate the collaboration diagram",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 2,
     "items": []
    },
    {
     "from": "DiagramGeneration",
     "to": "DomainConcepts",
     "text": "Read entities and relationships",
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
     "from": "DiagramGeneration",
     "to": "CollaborationDiagram",
     "text": "Write participants, boxes and messages",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 4,
     "items": [
      {
       "entity": "CollaborationDiagram",
       "class": "CollaborationDiagram",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "DiagramGeneration",
     "to": "BoundaryValidationReport",
     "text": "Write VR-1 to VR-4 results",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 5,
     "items": [
      {
       "entity": "BoundaryValidationReport",
       "class": "BoundaryValidationReport",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "HierarchyManagement",
     "text": "Decompose the participant",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 6,
     "items": []
    },
    {
     "from": "HierarchyManagement",
     "to": "ModelFolder",
     "text": "Create the numbered folder and stubs",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 7,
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
     "from": "HierarchyManagement",
     "to": "HierarchyMetadata",
     "text": "Record the node and refresh the index",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 8,
     "items": [
      {
       "entity": "HierarchyMetadata",
       "class": "HierarchyMetadata",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "DocumentationAutomation",
     "text": "Write the level's documents",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 9,
     "items": []
    },
    {
     "from": "DocumentationAutomation",
     "to": "CollaborationDiagram",
     "text": "Read the level's diagram",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 10,
     "items": [
      {
       "entity": "CollaborationDiagram",
       "class": "CollaborationDiagram",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "DocumentationAutomation",
     "to": "ModelFolder",
     "text": "Replace the stubs",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 11,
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
     "from": "AIAssistant",
     "to": "MigrationTools",
     "text": "Convert the folder names",
     "arrow": "->>",
     "kind": "request",
     "block": "b2",
     "branch": 0,
     "n": 12,
     "items": []
    },
    {
     "from": "MigrationTools",
     "to": "ModelFolder",
     "text": "Rename folders and rewrite links",
     "arrow": "->>",
     "kind": "request",
     "block": "b2",
     "branch": 0,
     "n": 13,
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
     "from": "MigrationTools",
     "to": "MigrationReport",
     "text": "Write the preview and report",
     "arrow": "->>",
     "kind": "request",
     "block": "b2",
     "branch": 0,
     "n": 14,
     "items": [
      {
       "entity": "MigrationReport",
       "class": "MigrationReport",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "OrgModelMapBuild",
     "text": "Build the map",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 15,
     "items": []
    },
    {
     "from": "OrgModelMapBuild",
     "to": "HierarchyMetadata",
     "text": "Read models, levels and names",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 16,
     "items": [
      {
       "entity": "HierarchyMetadata",
       "class": "HierarchyMetadata",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "OrgModelMapBuild",
     "to": "OrgModelMapPage",
     "text": "Write the page",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 17,
     "items": [
      {
       "entity": "OrgModelMapPage",
       "class": "OrgModelMapPage",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "ProcessModeling",
     "text": "Diagrams, folders and map ready",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 18,
     "items": [
      {
       "entity": "CollaborationDiagram",
       "class": "CollaborationDiagram",
       "role": "carry",
       "written_at": 4
      },
      {
       "entity": "BoundaryValidationReport",
       "class": "BoundaryValidationReport",
       "role": "carry",
       "written_at": 5
      },
      {
       "entity": "ModelFolder",
       "class": "ModelFolder",
       "role": "carry",
       "written_at": 7
      },
      {
       "entity": "HierarchyMetadata",
       "class": "HierarchyMetadata",
       "role": "carry",
       "written_at": 8
      },
      {
       "entity": "MigrationReport",
       "class": "MigrationReport",
       "role": "carry",
       "written_at": 14
      },
      {
       "entity": "OrgModelMapPage",
       "class": "OrgModelMapPage",
       "role": "carry",
       "written_at": 17
      }
     ]
    },
    {
     "from": "ProcessModeling",
     "to": "Developer",
     "text": "Diagrams, folders and map ready",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 19,
     "items": [
      {
       "entity": "CollaborationDiagram",
       "class": "CollaborationDiagram",
       "role": "carry",
       "written_at": 4
      },
      {
       "entity": "BoundaryValidationReport",
       "class": "BoundaryValidationReport",
       "role": "carry",
       "written_at": 5
      },
      {
       "entity": "ModelFolder",
       "class": "ModelFolder",
       "role": "carry",
       "written_at": 7
      },
      {
       "entity": "HierarchyMetadata",
       "class": "HierarchyMetadata",
       "role": "carry",
       "written_at": 8
      },
      {
       "entity": "MigrationReport",
       "class": "MigrationReport",
       "role": "carry",
       "written_at": 14
      },
      {
       "entity": "OrgModelMapPage",
       "class": "OrgModelMapPage",
       "role": "carry",
       "written_at": 17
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
       "label": "Each control participant to decompose",
       "first": 6,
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
       "label": "Tree made with earlier skill versions",
       "first": 12,
       "last": 14
      }
     ]
    }
   ],
   "documents": {
    "flow": {
     "path": "OrgDocument/orgModel/01/05/01/process.md",
     "text": "<!-- Identifier: P-05-01 -->\n\n# 01 - Process Modeling and Hierarchy Boundary — Process Flow\n\n**Hierarchy Level**: 2\n\n```mermaid\nflowchart TD\n    A[Domain concepts ready] --> S1[1. Generate the collaboration diagram]\n    S1 --> S2[2. Validate boundaries VR-1 to VR-4]\n    S2 --> Q1{Errors?}\n    Q1 -->|Yes| S1\n    Q1 -->|No| Q2{A control needs its own model?}\n    Q2 -->|Yes| S3[3. Decompose the participant]\n    S3 --> S4[4. Write the level's documents]\n    S4 --> Q2\n    Q2 -->|No| Q3{Tree uses old folder names?}\n    Q3 -->|Yes| S5[5. Convert the tree]\n    S5 --> S6\n    Q3 -->|No| S6[6. Build the org model map]\n    S6 --> Z[Models ready for review]\n```\n\n## Process Description\n\n### 1. Generate the collaboration diagram\nDraw the level's collaboration diagram from the domain concepts: infer each participant's stereotype, group participants into box boundaries, and write the messages.\n\n**Skill**: edps-diagram-generatecollaboration. **Test cases**: [tc-diagram-001](test-cases/tc-diagram-001.md), [tc-diagram-002](test-cases/tc-diagram-002.md), [tc-diagram-003](test-cases/tc-diagram-003.md), [tc-diagram-004](test-cases/tc-diagram-004.md), [tc-diagram-005](test-cases/tc-diagram-005.md), [tc-diagram-006](test-cases/tc-diagram-006.md), [tc-diagram-007](test-cases/tc-diagram-007.md), [tc-diagram-008](test-cases/tc-diagram-008.md)\n\n### 2. Validate boundaries\nCheck VR-1 to VR-4 and write the boundary validation report. In strict mode an error blocks the diagram; in advisory mode it is written as a comment.\n\n**Skill**: edps-diagram-generatecollaboration. **Test cases**: [tc-bv-001](test-cases/tc-bv-001.md), [tc-bv-002](test-cases/tc-bv-002.md), [tc-bv-003](test-cases/tc-bv-003.md), [tc-bv-004](test-cases/tc-bv-004.md), [tc-bv-005](test-cases/tc-bv-005.md), [tc-bv-006](test-cases/tc-bv-006.md), [tc-bv-007](test-cases/tc-bv-007.md), [tc-bv-008](test-cases/tc-bv-008.md), [tc-bv-009](test-cases/tc-bv-009.md), [tc-bv-010](test-cases/tc-bv-010.md), [tc-bv-011](test-cases/tc-bv-011.md), [tc-bv-012](test-cases/tc-bv-012.md), [tc-bv-013](test-cases/tc-bv-013.md), [tc-bv-014](test-cases/tc-bv-014.md)\n\n### 3. Decompose a control participant\nCreate the numbered sub-model folder with stub files, link it from the parent, and record it in the hierarchy metadata.\n\n**Skill**: edps-hierarchy-management. **Test cases**: [tc-hierarchy-001](test-cases/tc-hierarchy-001.md), [tc-hierarchy-002](test-cases/tc-hierarchy-002.md), [tc-hierarchy-003](test-cases/tc-hierarchy-003.md), [tc-hierarchy-004](test-cases/tc-hierarchy-004.md), [tc-hierarchy-005](test-cases/tc-hierarchy-005.md), [tc-hierarchy-006](test-cases/tc-hierarchy-006.md), [tc-hierarchy-007](test-cases/tc-hierarchy-007.md), [tc-hierarchy-008](test-cases/tc-hierarchy-008.md)\n\n### 4. Write the level's documents\nReplace the stubs with the level's main, process, collaboration and domain-model documents.\n\n**Skill**: edps-documentation-automation. **Test cases**: [tc-docauto-001](test-cases/tc-docauto-001.md), [tc-docauto-002](test-cases/tc-docauto-002.md), [tc-docauto-003](test-cases/tc-docauto-003.md), [tc-docauto-004](test-cases/tc-docauto-004.md)\n\n### 5. Convert a tree made with earlier skill versions\nPreview, then apply, the rename to number-only folder names, rewriting every link.\n\n**Skill**: edps-migration-tools. **Test cases**: [tc-migration-001](test-cases/tc-migration-001.md)\n\n### 6. Build the org model map\nRefresh the metadata and write the single-file map page.\n\n**Skill**: edps-org-model-map. **Test cases**: [tc-map-001](test-cases/tc-map-001.md)\n"
    },
    "domain_model": {
     "path": "OrgDocument/orgModel/01/05/01/domain-model.md",
     "text": "<!-- Identifier: D-05-01 -->\n\n# 01 - Process Modeling and Hierarchy Boundary — Domain Model\n\n**Hierarchy Level**: 2\n\nThe artifacts this process writes and reads. HierarchyMetadata and OrgModelMapPage are organization master data, defined in the [organization's domain model](../../../domain-model.md) and referenced here by name, since process 03 uses them too. ProcessNode keeps the properties it had in model 01 before PRJ-10.\n\n## Domain Class Diagram\n\n```mermaid\nclassDiagram\n    class DomainConcepts:::entity\n    class CollaborationDiagram:::entity {\n        +path: path\n        +participants: list\n        +boxBoundaries: list\n        +messages: list\n        +decompositions: list\n    }\n    class BoundaryValidationReport:::entity {\n        +overallStatus: string\n        +mode: string\n        +ruleResults: list\n    }\n    class ModelFolder:::entity\n    class HierarchyMetadata:::entity\n    class ProcessNode:::entity {\n        +nodeId: string\n        +label: string\n        +type: ParticipantStereotype\n        +status: string\n        +folder: path\n        +complexityMetrics: object\n    }\n    class MigrationReport:::entity {\n        +mode: string\n        +renames: list\n        +rewrittenLinks: list\n    }\n    class OrgModelMapPage:::entity\n    class ParticipantStereotype:::enum {\n        <<enumeration>>\n        ACTOR\n        BOUNDARY\n        CONTROL\n        ENTITY\n    }\n    CollaborationDiagram --> DomainConcepts : drawn from\n    BoundaryValidationReport --> CollaborationDiagram : checks\n    HierarchyMetadata \"1\" *-- \"1..*\" ProcessNode : nodes\n    ProcessNode --> ParticipantStereotype : typed as\n\n    classDef actor fill:#e1f5fe\n    classDef entity fill:#f3e5f5\n    classDef enum fill:#fff3e0\n    classDef ai fill:#e8f5e8\n```\n\n## Entities\n\n| Class | What it is | Defined | Owner |\n|---|---|---|---|\n| CollaborationDiagram | A model folder's collaboration diagram | here | DiagramGeneration |\n| BoundaryValidationReport | VR-1 to VR-4 results | here | DiagramGeneration |\n| ProcessNode | One participant in the metadata (kept from model 01) | here | HierarchyMetadata |\n| MigrationReport | Preview or report of a conversion | here | MigrationTools |\n| ParticipantStereotype | Actor, boundary, control or entity (kept from model 01) | here | CollaborationDiagram |\n\n## Lifecycles\n\n### ProcessNode\n\n```mermaid\nstateDiagram-v2\n    [*] --> Available : (recorded from the collaboration diagram)\n    Available --> Decomposed : (its sub-model folder is created)\n    Available --> Leaf : (ruled a leaf, or out of scope)\n    Leaf --> Decomposed : (decomposed after all)\n    Decomposed --> [*]\n    Leaf --> [*]\n```\n\n## Relationships to Other Models\n\n- HierarchyMetadata **describes** OrgModel ([the organization's domain model](../../../domain-model.md)).\n- CollaborationDiagram **is drawn from** DomainConcepts ([the organization's domain model](../../../domain-model.md)).\n- The Compliance and Validation stage ([07](../../07/main.md)) reads BoundaryValidationReport.\n- ModelFolder **holds** CollaborationDiagram (stated in [05](../domain-model.md)).\n- ProcessNode **is decomposed into** a ModelFolder (stated in [05](../domain-model.md)).\n- MigrationReport **renames** ModelFolder (stated in [05](../domain-model.md)).\n\n## Business Rules\n\n1. Only a control participant may be decomposed (VR-3).\n2. Exactly one external actor sends into a boundary (VR-1), and its first message lands on a boundary participant (VR-2).\n3. A boundary's participants should share one concern (VR-4, a warning only).\n4. Folders are named by number only; a model's name comes from its main.md heading.\n5. A filled document is never overwritten by a stub generator without confirmation (Content Guard).\n6. The metadata is refreshed before the map is built.\n"
    }
   }
  },
  "processes": [],
  "shared": [
   "DomainConcepts",
   "HierarchyMetadata",
   "OrgModelMapPage"
  ],
  "warnings": []
 }
};
