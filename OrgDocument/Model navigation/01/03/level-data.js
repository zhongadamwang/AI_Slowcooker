/* Model navigation level data for 01/03: its map and scene data. Written by the build. */
((window.ModelNavigation = window.ModelNavigation || {}).levels = window.ModelNavigation.levels || {})["01/03"] = {
 "folder": "01/03",
 "map": {
  "format": "org-model-map-level",
  "format_version": "3.0",
  "folder": "01/03",
  "model": {
   "id": "edps-skill-development-process/DomainAnalysis",
   "name": "Domain Analysis Boundary",
   "process": "edps-skill-development-process",
   "level": 2,
   "parent": "edps-skill-development-process",
   "children": [],
   "boundary": "edps-skill-development-process#EDPS Skill Development",
   "diagram": "OrgDocument/orgModel/01/03/collaboration.md",
   "domain_model": "OrgDocument/orgModel/01/03/domain-model.md",
   "boundaries": [
    "edps-skill-development-process/DomainAnalysis#Domain Analysis"
   ],
   "entities": [
    "edps-skill-development-process/DomainAlignment",
    "edps-skill-development-process/NewConceptProposal",
    "edps-skill-development-process/RequirementsSet",
    "edps-skill-development-process/OrgModel",
    "edps-skill-development-process/DomainConcepts"
   ],
   "placeholders": [],
   "linked_models": [
    "01",
    "01/02",
    "01/05",
    "01/05/01",
    "01/05/02",
    "01/06",
    "01/07"
   ],
   "child_boundaries": {}
  },
  "boundaries": [
   {
    "id": "edps-skill-development-process/DomainAnalysis#Domain Analysis",
    "model": "edps-skill-development-process/DomainAnalysis",
    "label": "Domain Analysis",
    "color": null,
    "entities": [
     "edps-skill-development-process/DomainAlignment",
     "edps-skill-development-process/NewConceptProposal",
     "edps-skill-development-process/RequirementsSet",
     "edps-skill-development-process/OrgModel",
     "edps-skill-development-process/DomainConcepts"
    ],
    "participant_count": 5
   }
  ],
  "entities": [
   {
    "id": "edps-skill-development-process/DomainAlignment",
    "model": "edps-skill-development-process/DomainAnalysis",
    "boundary": "edps-skill-development-process/DomainAnalysis#Domain Analysis",
    "name": "Domain Alignment",
    "participant": "DomainAlignment",
    "class": "DomainAlignment",
    "class_source": "OrgDocument/orgModel/01/03/domain-model.md",
    "properties": [
     {
      "name": "entityAlignments",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "terminologyAlignments",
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
      "name": "recommendations",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "EntityAlignment",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/NewConceptProposal",
    "model": "edps-skill-development-process/DomainAnalysis",
    "boundary": "edps-skill-development-process/DomainAnalysis#Domain Analysis",
    "name": "New Concept Proposal",
    "participant": "NewConceptProposal",
    "class": "NewConceptProposal",
    "class_source": "OrgDocument/orgModel/01/03/domain-model.md",
    "properties": [
     {
      "name": "proposals",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "coveredRequirements",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "placement",
      "type": "string",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "ConceptProposal",
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/RequirementsSet",
    "model": "edps-skill-development-process/DomainAnalysis",
    "boundary": "edps-skill-development-process/DomainAnalysis#Domain Analysis",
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
    "id": "edps-skill-development-process/OrgModel",
    "model": "edps-skill-development-process/DomainAnalysis",
    "boundary": "edps-skill-development-process/DomainAnalysis#Domain Analysis",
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
    "id": "edps-skill-development-process/DomainConcepts",
    "model": "edps-skill-development-process/DomainAnalysis",
    "boundary": "edps-skill-development-process/DomainAnalysis#Domain Analysis",
    "name": "Domain Concepts",
    "participant": "DomainConcepts",
    "class": "DomainConcepts",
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
    "cross_boundary": false,
    "cross_model": false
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
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/DomainAnalysis:NewConceptProposal->DomainAlignment:1",
    "model": "edps-skill-development-process/DomainAnalysis",
    "kind": "association",
    "label": "fills gaps of",
    "source_class": "NewConceptProposal",
    "target_class": "DomainAlignment",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "edps-skill-development-process/NewConceptProposal",
    "target_entity": "edps-skill-development-process/DomainAlignment",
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
    "class": "DomainAlignment",
    "properties": [
     {
      "name": "entityAlignments",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "terminologyAlignments",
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
      "name": "recommendations",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "NewConceptProposal",
    "properties": [
     {
      "name": "proposals",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "coveredRequirements",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "placement",
      "type": "string",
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
  "folder": "01/03",
  "scene": {
   "id": "01/03",
   "name": "Domain Analysis Boundary",
   "process": "01",
   "level": 2,
   "path": "OrgDocument/orgModel/01/03/collaboration.md",
   "parent": {
    "scene": "01",
    "participant": "DomainAnalysis"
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
     "id": "DomainAnalysis",
     "label": "Domain Analysis",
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
     "box": "Domain Analysis",
     "sub_scene": null,
     "figure": "boundary",
     "class": null
    },
    {
     "id": "ConceptExtraction",
     "label": "Concept Extraction",
     "type": "control",
     "box": "Domain Analysis",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "EntityAlignment",
     "label": "Entity Alignment",
     "type": "control",
     "box": "Domain Analysis",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "ConceptProposal",
     "label": "Concept Proposal",
     "type": "control",
     "box": "Domain Analysis",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "RequirementsSet",
     "label": "Requirements Set",
     "type": "entity",
     "box": "Domain Analysis",
     "sub_scene": null,
     "figure": "entity",
     "class": "RequirementsSet"
    },
    {
     "id": "OrgModel",
     "label": "Org Model",
     "type": "entity",
     "box": "Domain Analysis",
     "sub_scene": null,
     "figure": "entity",
     "class": "OrgModel"
    },
    {
     "id": "DomainConcepts",
     "label": "Domain Concepts",
     "type": "entity",
     "box": "Domain Analysis",
     "sub_scene": null,
     "figure": "entity",
     "class": "DomainConcepts"
    },
    {
     "id": "DomainAlignment",
     "label": "Domain Alignment",
     "type": "entity",
     "box": "Domain Analysis",
     "sub_scene": null,
     "figure": "entity",
     "class": "DomainAlignment"
    },
    {
     "id": "NewConceptProposal",
     "label": "New Concept Proposal",
     "type": "entity",
     "box": "Domain Analysis",
     "sub_scene": null,
     "figure": "entity",
     "class": "NewConceptProposal"
    }
   ],
   "boxes": [
    {
     "label": "Domain Analysis",
     "participants": [
      "AIAssistant",
      "ConceptExtraction",
      "EntityAlignment",
      "ConceptProposal",
      "RequirementsSet",
      "OrgModel",
      "DomainConcepts",
      "DomainAlignment",
      "NewConceptProposal"
     ]
    }
   ],
   "steps": [
    {
     "from": "Developer",
     "to": "DomainAnalysis",
     "text": "Analyse the domain",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 0,
     "items": []
    },
    {
     "from": "DomainAnalysis",
     "to": "AIAssistant",
     "text": "Analyse the domain",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 1,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "ConceptExtraction",
     "text": "Extract the concepts",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 2,
     "items": []
    },
    {
     "from": "ConceptExtraction",
     "to": "RequirementsSet",
     "text": "Read requirements and goals",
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
     "from": "ConceptExtraction",
     "to": "DomainConcepts",
     "text": "Write entities, concepts, terms and relationships",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 4,
     "items": [
      {
       "entity": "DomainConcepts",
       "class": "DomainConcepts",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "EntityAlignment",
     "text": "Align with the org model",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 5,
     "items": []
    },
    {
     "from": "EntityAlignment",
     "to": "DomainConcepts",
     "text": "Read the concepts",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 6,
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
     "from": "EntityAlignment",
     "to": "OrgModel",
     "text": "Read domain models and vocabularies",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 7,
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
     "from": "EntityAlignment",
     "to": "DomainAlignment",
     "text": "Write matches and conflicts",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 8,
     "items": [
      {
       "entity": "DomainAlignment",
       "class": "DomainAlignment",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "ConceptProposal",
     "text": "Propose missing concepts",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 9,
     "items": []
    },
    {
     "from": "ConceptProposal",
     "to": "DomainAlignment",
     "text": "Read the gaps",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 10,
     "items": [
      {
       "entity": "DomainAlignment",
       "class": "DomainAlignment",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "ConceptProposal",
     "to": "NewConceptProposal",
     "text": "Write the proposals",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 11,
     "items": [
      {
       "entity": "NewConceptProposal",
       "class": "NewConceptProposal",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "DomainAnalysis",
     "text": "Concepts, alignment and proposals ready",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 12,
     "items": [
      {
       "entity": "DomainConcepts",
       "class": "DomainConcepts",
       "role": "carry",
       "written_at": 4
      },
      {
       "entity": "DomainAlignment",
       "class": "DomainAlignment",
       "role": "carry",
       "written_at": 8
      },
      {
       "entity": "NewConceptProposal",
       "class": "NewConceptProposal",
       "role": "carry",
       "written_at": 11
      }
     ]
    },
    {
     "from": "DomainAnalysis",
     "to": "Developer",
     "text": "Concepts, alignment and proposals ready",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 13,
     "items": [
      {
       "entity": "DomainConcepts",
       "class": "DomainConcepts",
       "role": "carry",
       "written_at": 4
      },
      {
       "entity": "DomainAlignment",
       "class": "DomainAlignment",
       "role": "carry",
       "written_at": 8
      },
      {
       "entity": "NewConceptProposal",
       "class": "NewConceptProposal",
       "role": "carry",
       "written_at": 11
      }
     ]
    }
   ],
   "blocks": [],
   "documents": {
    "flow": {
     "path": "OrgDocument/orgModel/01/03/process.md",
     "text": "<!-- Identifier: P-03 -->\n\n# 03 - Domain Analysis Boundary — Process Flow\n\n**Hierarchy Level**: 1\n\n```mermaid\nflowchart TD\n    A[Requirements and goals ready] --> S1[1. Extract the concepts]\n    S1 --> S2[2. Align with the org model]\n    S2 --> Q1{Gaps or conflicts?}\n    Q1 -->|Yes| S3[3. Propose new concepts]\n    S3 --> Z\n    Q1 -->|No| Z[Ready for design and integration]\n```\n\n## Process Description\n\n### 1. Extract the concepts\nExtract entities with attributes and operations, concepts, terms and relationships, grouped by domain area.\n\n**Skill**: edps-domain-extractconcepts. **Test cases**: [tc-domain-001](test-cases/tc-domain-001.md)\n\n### 2. Align with the org model\nMatch each concept to the existing models and vocabularies and record conflicts.\n\n**Skill**: edps-domain-alignentities. **Test cases**: [tc-domain-002](test-cases/tc-domain-002.md)\n\n### 3. Propose new concepts\nPropose the concepts the models are missing, with the requirements each covers.\n\n**Skill**: edps-domain-proposenewconcepts. **Test cases**: [tc-domain-003](test-cases/tc-domain-003.md)\n"
    },
    "domain_model": {
     "path": "OrgDocument/orgModel/01/03/domain-model.md",
     "text": "<!-- Identifier: D-03 -->\n\n# 03 - Domain Analysis Boundary — Domain Model\n\n**Hierarchy Level**: 1\n\nRequirementsSet, OrgModel and DomainConcepts are organization master data, defined in [the organization's domain model](../../domain-model.md) and referenced here by name. Model 01 had no content for this stage before PRJ-10.\n\n## Domain Class Diagram\n\n```mermaid\nclassDiagram\n    class RequirementsSet:::entity\n    class OrgModel:::entity\n    class DomainConcepts:::entity\n    class DomainAlignment:::entity {\n        +entityAlignments: list\n        +terminologyAlignments: list\n        +conflicts: list\n        +recommendations: list\n    }\n    class NewConceptProposal:::entity {\n        +proposals: list\n        +coveredRequirements: list\n        +placement: string\n    }\n    DomainAlignment --> DomainConcepts : aligns\n    DomainAlignment --> OrgModel : compares with\n    NewConceptProposal --> DomainAlignment : fills gaps of\n\n    classDef actor fill:#e1f5fe\n    classDef entity fill:#f3e5f5\n    classDef enum fill:#fff3e0\n    classDef ai fill:#e8f5e8\n```\n\n## Entities\n\n| Class | What it is | Defined | Owner |\n|---|---|---|---|\n| DomainAlignment | Matches and conflicts with the org model | here | EntityAlignment |\n| NewConceptProposal | Proposed missing concepts | here | ConceptProposal |\n\n## Relationships to Other Models\n\n- DomainConcepts **is extracted from** RequirementsSet ([the organization's domain model](../../domain-model.md)).\n- DomainAlignment **compares with** OrgModel ([the organization's domain model](../../domain-model.md)).\n- [06](../06/main.md)'s integration plan reads DomainAlignment and NewConceptProposal.\n\n## Business Rules\n\n1. Every concept, entity and relationship cites the requirements it came from.\n2. This stage never edits the org model.\n3. A concept that matches an existing one uses the organization's term.\n"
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
