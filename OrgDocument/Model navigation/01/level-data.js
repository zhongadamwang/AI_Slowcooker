/* Model navigation level data for 01: its map and scene data. Written by the build. */
((window.ModelNavigation = window.ModelNavigation || {}).levels = window.ModelNavigation.levels || {})["01"] = {
 "folder": "01",
 "map": {
  "format": "org-model-map-level",
  "format_version": "3.0",
  "folder": "01",
  "model": {
   "id": "edps-skill-development-process",
   "name": "EDPS Skill Development Process",
   "process": "edps-skill-development-process",
   "level": 1,
   "parent": "organisation",
   "children": [
    "edps-skill-development-process/ProjectTracking",
    "edps-skill-development-process/RequirementsProcessing",
    "edps-skill-development-process/DomainAnalysis",
    "edps-skill-development-process/Planning",
    "edps-skill-development-process/DesignVisualization",
    "edps-skill-development-process/ChangeIntegration",
    "edps-skill-development-process/ComplianceValidation",
    "edps-skill-development-process/OrchestrationMeta"
   ],
   "boundary": null,
   "diagram": "OrgDocument/orgModel/01/collaboration.md",
   "domain_model": "OrgDocument/orgModel/01/domain-model.md",
   "boundaries": [
    "edps-skill-development-process#EDPS Skill Development"
   ],
   "entities": [
    "edps-skill-development-process/ProjectRecord",
    "edps-skill-development-process/RequirementsSet",
    "edps-skill-development-process/DomainConcepts",
    "edps-skill-development-process/TaskBreakdown",
    "edps-skill-development-process/OrgModel",
    "edps-skill-development-process/AIAgentSkill"
   ],
   "placeholders": [],
   "linked_models": [
    "01/01",
    "01/02",
    "01/03",
    "01/04",
    "01/05",
    "01/05/01",
    "01/05/02",
    "01/06",
    "01/07",
    "01/08"
   ],
   "child_boundaries": {
    "edps-skill-development-process/ProjectTracking": "edps-skill-development-process#EDPS Skill Development",
    "edps-skill-development-process/RequirementsProcessing": "edps-skill-development-process#EDPS Skill Development",
    "edps-skill-development-process/DomainAnalysis": "edps-skill-development-process#EDPS Skill Development",
    "edps-skill-development-process/Planning": "edps-skill-development-process#EDPS Skill Development",
    "edps-skill-development-process/DesignVisualization": "edps-skill-development-process#EDPS Skill Development",
    "edps-skill-development-process/ChangeIntegration": "edps-skill-development-process#EDPS Skill Development",
    "edps-skill-development-process/ComplianceValidation": "edps-skill-development-process#EDPS Skill Development",
    "edps-skill-development-process/OrchestrationMeta": "edps-skill-development-process#EDPS Skill Development"
   }
  },
  "boundaries": [
   {
    "id": "edps-skill-development-process#EDPS Skill Development",
    "model": "edps-skill-development-process",
    "label": "EDPS Skill Development",
    "color": null,
    "entities": [
     "edps-skill-development-process/ProjectRecord",
     "edps-skill-development-process/RequirementsSet",
     "edps-skill-development-process/DomainConcepts",
     "edps-skill-development-process/TaskBreakdown",
     "edps-skill-development-process/OrgModel",
     "edps-skill-development-process/AIAgentSkill"
    ],
    "participant_count": 15
   }
  ],
  "entities": [
   {
    "id": "edps-skill-development-process/ProjectRecord",
    "model": "edps-skill-development-process",
    "boundary": "edps-skill-development-process#EDPS Skill Development",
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
    "id": "edps-skill-development-process/RequirementsSet",
    "model": "edps-skill-development-process",
    "boundary": "edps-skill-development-process#EDPS Skill Development",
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
    "model": "edps-skill-development-process",
    "boundary": "edps-skill-development-process#EDPS Skill Development",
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
    "id": "edps-skill-development-process/TaskBreakdown",
    "model": "edps-skill-development-process",
    "boundary": "edps-skill-development-process#EDPS Skill Development",
    "name": "Task Breakdown",
    "participant": "TaskBreakdown",
    "class": "TaskBreakdown",
    "class_source": "OrgDocument/orgModel/domain-model.md",
    "properties": [],
    "operations": [],
    "owner": "Organization",
    "placed_under": null,
    "home": ""
   },
   {
    "id": "edps-skill-development-process/OrgModel",
    "model": "edps-skill-development-process",
    "boundary": "edps-skill-development-process#EDPS Skill Development",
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
    "model": "edps-skill-development-process",
    "boundary": "edps-skill-development-process#EDPS Skill Development",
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
    "id": "edps-skill-development-process/EffortEstimate",
    "model": "edps-skill-development-process/Planning",
    "name": "Effort Estimate",
    "class": "EffortEstimate"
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
    "id": "edps-skill-development-process/IntegrationTestReport",
    "model": "edps-skill-development-process/ComplianceValidation",
    "name": "Integration Test Report",
    "class": "IntegrationTestReport"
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
    "id": "edps-skill-development-process/ProjectSchedule",
    "model": "edps-skill-development-process/Planning",
    "name": "Project Schedule",
    "class": "ProjectSchedule"
   },
   {
    "id": "edps-skill-development-process/ProjectState",
    "model": "edps-skill-development-process/OrchestrationMeta",
    "name": "Project State",
    "class": "ProjectState"
   },
   {
    "id": "edps-skill-development-process/ScopeAnalysis",
    "model": "edps-skill-development-process/RequirementsProcessing",
    "name": "Scope Analysis",
    "class": "ScopeAnalysis"
   },
   {
    "id": "edps-skill-development-process/SkillRegistry",
    "model": "edps-skill-development-process/OrchestrationMeta",
    "name": "Skill Registry",
    "class": "SkillRegistry"
   },
   {
    "id": "edps-skill-development-process/StatusReport",
    "model": "edps-skill-development-process/ProjectTracking",
    "name": "Status Report",
    "class": "StatusReport"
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
    "cross_boundary": true,
    "cross_model": true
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
    "cross_boundary": false,
    "cross_model": false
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
    "cross_boundary": false,
    "cross_model": false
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
    "cross_boundary": false,
    "cross_model": false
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
  "classes": [],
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
   },
   {
    "class": "SkillCategory",
    "process": "edps-skill-development-process",
    "model": "organisation"
   }
  ],
  "warnings": []
 },
 "scene": {
  "format": "process-navigator-level",
  "format_version": "2.0",
  "folder": "01",
  "scene": {
   "id": "01",
   "name": "EDPS Skill Development Process",
   "process": "01",
   "level": 1,
   "path": "OrgDocument/orgModel/01/collaboration.md",
   "parent": null,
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
     "id": "AIAssistant",
     "label": "AI Assistant",
     "type": "boundary",
     "box": "EDPS Skill Development",
     "sub_scene": null,
     "figure": "boundary",
     "class": null
    },
    {
     "id": "ProjectTracking",
     "label": "Project Initialization and Tracking",
     "type": "control",
     "box": "EDPS Skill Development",
     "sub_scene": "01/01",
     "figure": "control",
     "class": null
    },
    {
     "id": "RequirementsProcessing",
     "label": "Requirements Processing",
     "type": "control",
     "box": "EDPS Skill Development",
     "sub_scene": "01/02",
     "figure": "control",
     "class": null
    },
    {
     "id": "DomainAnalysis",
     "label": "Domain Analysis",
     "type": "control",
     "box": "EDPS Skill Development",
     "sub_scene": "01/03",
     "figure": "control",
     "class": null
    },
    {
     "id": "Planning",
     "label": "Planning",
     "type": "control",
     "box": "EDPS Skill Development",
     "sub_scene": "01/04",
     "figure": "control",
     "class": null
    },
    {
     "id": "DesignVisualization",
     "label": "Design and Visualization",
     "type": "control",
     "box": "EDPS Skill Development",
     "sub_scene": "01/05",
     "figure": "control",
     "class": null
    },
    {
     "id": "ChangeIntegration",
     "label": "Process, Change and Model Integration",
     "type": "control",
     "box": "EDPS Skill Development",
     "sub_scene": "01/06",
     "figure": "control",
     "class": null
    },
    {
     "id": "ComplianceValidation",
     "label": "Compliance and Validation",
     "type": "control",
     "box": "EDPS Skill Development",
     "sub_scene": "01/07",
     "figure": "control",
     "class": null
    },
    {
     "id": "OrchestrationMeta",
     "label": "Orchestration and Meta",
     "type": "control",
     "box": "EDPS Skill Development",
     "sub_scene": "01/08",
     "figure": "control",
     "class": null
    },
    {
     "id": "ProjectRecord",
     "label": "Project Record",
     "type": "entity",
     "box": "EDPS Skill Development",
     "sub_scene": null,
     "figure": "entity",
     "class": "ProjectRecord"
    },
    {
     "id": "RequirementsSet",
     "label": "Requirements Set",
     "type": "entity",
     "box": "EDPS Skill Development",
     "sub_scene": null,
     "figure": "entity",
     "class": "RequirementsSet"
    },
    {
     "id": "DomainConcepts",
     "label": "Domain Concepts",
     "type": "entity",
     "box": "EDPS Skill Development",
     "sub_scene": null,
     "figure": "entity",
     "class": "DomainConcepts"
    },
    {
     "id": "TaskBreakdown",
     "label": "Task Breakdown",
     "type": "entity",
     "box": "EDPS Skill Development",
     "sub_scene": null,
     "figure": "entity",
     "class": "TaskBreakdown"
    },
    {
     "id": "OrgModel",
     "label": "Org Model",
     "type": "entity",
     "box": "EDPS Skill Development",
     "sub_scene": null,
     "figure": "entity",
     "class": "OrgModel"
    },
    {
     "id": "AIAgentSkill",
     "label": "AI Agent Skill",
     "type": "entity",
     "box": "EDPS Skill Development",
     "sub_scene": null,
     "figure": "entity",
     "class": "AIAgentSkill"
    }
   ],
   "boxes": [
    {
     "label": "EDPS Skill Development",
     "participants": [
      "AIAssistant",
      "ProjectTracking",
      "RequirementsProcessing",
      "DomainAnalysis",
      "Planning",
      "DesignVisualization",
      "ChangeIntegration",
      "ComplianceValidation",
      "OrchestrationMeta",
      "ProjectRecord",
      "RequirementsSet",
      "DomainConcepts",
      "TaskBreakdown",
      "OrgModel",
      "AIAgentSkill"
     ]
    }
   ],
   "steps": [
    {
     "from": "ProjectOwner",
     "to": "Developer",
     "text": "Request a skill improvement",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 0,
     "items": []
    },
    {
     "from": "Developer",
     "to": "AIAssistant",
     "text": "Start an iteration project",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 1,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "OrchestrationMeta",
     "text": "Recommend the skill sequence",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 2,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "ProjectTracking",
     "text": "Create the project record",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 3,
     "items": []
    },
    {
     "from": "ProjectTracking",
     "to": "ProjectRecord",
     "text": "Write folders, plan and tracking",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 4,
     "items": [
      {
       "entity": "ProjectRecord",
       "class": "ProjectRecord",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "RequirementsProcessing",
     "text": "Ingest the source material",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 5,
     "items": []
    },
    {
     "from": "RequirementsProcessing",
     "to": "RequirementsSet",
     "text": "Write requirements and goals",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 6,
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
     "to": "DomainAnalysis",
     "text": "Extract and align domain concepts",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 7,
     "items": []
    },
    {
     "from": "DomainAnalysis",
     "to": "RequirementsSet",
     "text": "Read requirements and goals",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 8,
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
     "from": "DomainAnalysis",
     "to": "OrgModel",
     "text": "Read existing models",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 9,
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
     "from": "DomainAnalysis",
     "to": "DomainConcepts",
     "text": "Write concepts and alignment",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 10,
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
     "to": "Planning",
     "text": "Derive, estimate and schedule tasks",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 11,
     "items": []
    },
    {
     "from": "Planning",
     "to": "RequirementsSet",
     "text": "Read requirements, goals and scope",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 12,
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
     "from": "Planning",
     "to": "TaskBreakdown",
     "text": "Write tasks, estimates and schedule",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 13,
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
     "to": "Developer",
     "text": "Plan ready",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 14,
     "items": [
      {
       "entity": "ProjectRecord",
       "class": "ProjectRecord",
       "role": "carry",
       "written_at": 4
      },
      {
       "entity": "RequirementsSet",
       "class": "RequirementsSet",
       "role": "carry",
       "written_at": 6
      },
      {
       "entity": "DomainConcepts",
       "class": "DomainConcepts",
       "role": "carry",
       "written_at": 10
      },
      {
       "entity": "TaskBreakdown",
       "class": "TaskBreakdown",
       "role": "carry",
       "written_at": 13
      }
     ]
    },
    {
     "from": "Developer",
     "to": "ProjectOwner",
     "text": "Ask for plan approval",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 15,
     "items": []
    },
    {
     "from": "ProjectOwner",
     "to": "Developer",
     "text": "Plan approved",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 16,
     "items": []
    },
    {
     "from": "Developer",
     "to": "AIAssistant",
     "text": "Record the approved plan",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 17,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "ProjectTracking",
     "text": "Write the plan and tracking",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 18,
     "items": []
    },
    {
     "from": "ProjectTracking",
     "to": "TaskBreakdown",
     "text": "Read tasks, estimates and schedule",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 19,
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
     "from": "ProjectTracking",
     "to": "ProjectRecord",
     "text": "Write project plan and task tracking",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 20,
     "items": [
      {
       "entity": "ProjectRecord",
       "class": "ProjectRecord",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "Developer",
     "to": "AIAssistant",
     "text": "Work on the next task",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 21,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "DesignVisualization",
     "text": "Model processes, use cases and UI",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 22,
     "items": []
    },
    {
     "from": "DesignVisualization",
     "to": "DomainConcepts",
     "text": "Read the concepts",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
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
     "from": "DesignVisualization",
     "to": "RequirementsSet",
     "text": "Read the requirements",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 24,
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
     "from": "DesignVisualization",
     "to": "OrgModel",
     "text": "Draft diagrams and model folders",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 25,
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
     "to": "OrchestrationMeta",
     "text": "Build or change the skill",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 26,
     "items": []
    },
    {
     "from": "OrchestrationMeta",
     "to": "ProjectRecord",
     "text": "Read the project's outputs",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 27,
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
     "from": "OrchestrationMeta",
     "to": "AIAgentSkill",
     "text": "Write SKILL.md, scripts and gate",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 28,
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
     "from": "AIAssistant",
     "to": "ComplianceValidation",
     "text": "Run gates, tests and model checks",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 29,
     "items": []
    },
    {
     "from": "ComplianceValidation",
     "to": "OrgModel",
     "text": "Check the models",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 30,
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
     "from": "ComplianceValidation",
     "to": "AIAgentSkill",
     "text": "Run each skill's checks",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 31,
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
     "from": "AIAssistant",
     "to": "ProjectTracking",
     "text": "Record task progress",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 32,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "ChangeIntegration",
     "text": "Apply accepted changes",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 33,
     "items": []
    },
    {
     "from": "ChangeIntegration",
     "to": "DomainConcepts",
     "text": "Read alignment and proposals",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 34,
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
     "from": "ChangeIntegration",
     "to": "OrgModel",
     "text": "Update model documents",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 35,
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
     "to": "Developer",
     "text": "Iteration ready for review",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 36,
     "items": [
      {
       "entity": "OrgModel",
       "class": "OrgModel",
       "role": "carry",
       "written_at": 25
      },
      {
       "entity": "AIAgentSkill",
       "class": "AIAgentSkill",
       "role": "carry",
       "written_at": 28
      }
     ]
    },
    {
     "from": "Developer",
     "to": "ProjectOwner",
     "text": "Ask for sign-off",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 37,
     "items": []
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
       "label": "Each task",
       "first": 21,
       "last": 32
      }
     ]
    }
   ],
   "documents": {
    "flow": {
     "path": "OrgDocument/orgModel/01/process.md",
     "text": "<!-- Identifier: P-01 -->\n\n# 01 - EDPS Skill Development Process — Process Flow\n\n**Hierarchy Level**: 0\n\n```mermaid\nflowchart TD\n    A[Owner requests an improvement] --> S1[1. Start the iteration project]\n    S1 --> S2[2. Process requirements]\n    S2 --> S3[3. Analyse domain concepts]\n    S3 --> S4[4. Plan the work]\n    S4 --> Q1{Plan approved?}\n    Q1 -->|No| S2\n    Q1 -->|Yes| S5[5. Build each task: design, build, check, record]\n    S5 --> Q2{All tasks done and checks pass?}\n    Q2 -->|No| S5\n    Q2 -->|Yes| S6[6. Integrate accepted changes]\n    S6 --> S7[7. Sign off and release]\n    S7 --> Q3{Owner signs off?}\n    Q3 -->|No, changes needed| S5\n    Q3 -->|Yes| S8[8. Start the next iteration]\n    S8 --> A\n```\n\n## Process Description\n\n### 1. Start the iteration project\nThe Project Owner asks for an improvement. The Developer starts an iteration project; the AI Assistant recommends the skill sequence (08) and creates the project record (01).\n\n**Stages**: 01, 08. **Test case**: [tc-iteration-001](test-cases/tc-iteration-001.md)\n\n### 2. Process requirements\nThe source material is turned into numbered requirements and goals (02).\n\n**Stages**: 02. **Test case**: [tc-iteration-002](test-cases/tc-iteration-002.md)\n\n### 3. Analyse domain concepts\nThe concepts in the requirements are extracted and aligned with the org model (03).\n\n**Stages**: 03. **Test case**: [tc-iteration-003](test-cases/tc-iteration-003.md)\n\n### 4. Plan the work\nTasks are derived, estimated and scheduled (04); the Developer asks the Project Owner to approve the plan.\n\n**Stages**: 04. **Test case**: [tc-iteration-004](test-cases/tc-iteration-004.md)\n\n### 5. Build each task\nFor each task: model and design (05), build or change the skill (08), check it with gates, tests and model checks (07), and record progress (01).\n\n**Stages**: 05, 08, 07, 01. **Test case**: [tc-iteration-005](test-cases/tc-iteration-005.md)\n\n### 6. Integrate accepted changes\nAccepted changes to processes and concepts are applied to the organization's models (06).\n\n**Stages**: 06. **Test case**: [tc-iteration-006](test-cases/tc-iteration-006.md)\n\n### 7. Sign off and release\nThe Developer asks the Project Owner for sign-off; the final checks pass (07) and the release is recorded in the project record (01).\n\n**Stages**: 07, 01. **Test case**: [tc-iteration-007](test-cases/tc-iteration-007.md)\n\n### 8. Start the next iteration\nFeedback and change requests are recorded (06) and become the input to the next iteration project.\n\n**Stages**: 06. **Test case**: [tc-iteration-008](test-cases/tc-iteration-008.md)\n"
    },
    "domain_model": {
     "path": "OrgDocument/orgModel/01/domain-model.md",
     "text": "<!-- Identifier: D-01 -->\n\n# 01 - EDPS Skill Development Process — Domain Model\n\n**Hierarchy Level**: 0\n\nThis process root defines no classes of its own. The artifacts that more than one stage uses (PRJ-10 DD-004) are **organization master data**, defined in the [organization's domain model](../domain-model.md) and referenced here by name; every stage references them the same way. Each stage's own artifacts are defined in its child model ([entity placement](../../../.github/skills/edps-hierarchy-management/references/entity-placement.md)).\n\n## Domain Class Diagram\n\n```mermaid\nclassDiagram\n    class Developer:::actor {\n        +role: string\n        +startIteration()\n        +requestApproval()\n    }\n    class ProjectOwner:::actor {\n        +role: string\n        +requestImprovement()\n        +approvePlan()\n        +signOff()\n    }\n    class AIAgentSkill:::ai\n    class ProjectRecord:::entity\n    class RequirementsSet:::entity\n    class DomainConcepts:::entity\n    class TaskBreakdown:::entity\n    class OrgModel:::entity\n    class SkillCategory:::enum\n    ProjectOwner --> ProjectRecord : approves\n    Developer --> ProjectRecord : works in\n\n    classDef actor fill:#e1f5fe\n    classDef entity fill:#f3e5f5\n    classDef enum fill:#fff3e0\n    classDef ai fill:#e8f5e8\n```\n\n## Actors\n\n- **Developer**: runs the iteration project through the AI Assistant.\n- **Project Owner**: requests improvements, approves the plan, signs off.\n\n## Entities\n\n| Class | What it is | Where it lives | Owner |\n|---|---|---|---|\n\nNone: the shared artifacts are organization master data (see above).\n\n## Business Rules\n\n1. Every iteration project has a project record before any analysis starts.\n2. The Project Owner approves the plan before tasks start, and signs off before release. In solo mode the Developer may record this approval for themself.\n3. An AI agent skill is released only when its gate passes and the suite's checks pass.\n4. Every requirement, task and check traces back to the project record it belongs to.\n5. Changes to the org model are made only through the Process, Change and Model Integration stage.\n"
    }
   }
  },
  "processes": [],
  "shared": [
   "AIAgentSkill",
   "DomainConcepts",
   "OrgModel",
   "ProjectRecord",
   "RequirementsSet",
   "TaskBreakdown"
  ],
  "warnings": []
 }
};
