/* Model navigation level data for 03: its map and scene data. Written by the build. */
((window.ModelNavigation = window.ModelNavigation || {}).levels = window.ModelNavigation.levels || {})["03"] = {
 "folder": "03",
 "map": {
  "format": "org-model-map-level",
  "format_version": "3.0",
  "folder": "03",
  "model": {
   "id": "org-model-maintenance-and-viewing",
   "name": "Org Model Maintenance and Viewing",
   "process": "org-model-maintenance-and-viewing",
   "level": 1,
   "parent": "organisation",
   "children": [],
   "boundary": null,
   "diagram": "OrgDocument/orgModel/03/collaboration.md",
   "domain_model": "OrgDocument/orgModel/03/domain-model.md",
   "boundaries": [
    "org-model-maintenance-and-viewing#Org Model Maintenance"
   ],
   "entities": [
    "org-model-maintenance-and-viewing/ProjectAnalysis",
    "org-model-maintenance-and-viewing/OrgModel",
    "org-model-maintenance-and-viewing/HierarchyMetadata",
    "org-model-maintenance-and-viewing/HierarchyIndex",
    "org-model-maintenance-and-viewing/OrgModelMapPage"
   ],
   "placeholders": [],
   "linked_models": [],
   "child_boundaries": {}
  },
  "boundaries": [
   {
    "id": "org-model-maintenance-and-viewing#Org Model Maintenance",
    "model": "org-model-maintenance-and-viewing",
    "label": "Org Model Maintenance",
    "color": null,
    "entities": [
     "org-model-maintenance-and-viewing/ProjectAnalysis",
     "org-model-maintenance-and-viewing/OrgModel",
     "org-model-maintenance-and-viewing/HierarchyMetadata",
     "org-model-maintenance-and-viewing/HierarchyIndex",
     "org-model-maintenance-and-viewing/OrgModelMapPage"
    ],
    "participant_count": 9
   }
  ],
  "entities": [
   {
    "id": "org-model-maintenance-and-viewing/ProjectAnalysis",
    "model": "org-model-maintenance-and-viewing",
    "boundary": "org-model-maintenance-and-viewing#Org Model Maintenance",
    "name": "Project Analysis",
    "participant": "ProjectAnalysis",
    "class": "ProjectAnalysis",
    "class_source": "OrgDocument/orgModel/03/domain-model.md",
    "properties": [
     {
      "name": "projectId",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "domainAlignment",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "integrationPlan",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "acceptedChanges",
      "type": "list",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "ProjectAnalysis",
    "placed_under": null,
    "home": null
   },
   {
    "id": "org-model-maintenance-and-viewing/OrgModel",
    "model": "org-model-maintenance-and-viewing",
    "boundary": "org-model-maintenance-and-viewing#Org Model Maintenance",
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
    "id": "org-model-maintenance-and-viewing/HierarchyMetadata",
    "model": "org-model-maintenance-and-viewing",
    "boundary": "org-model-maintenance-and-viewing#Org Model Maintenance",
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
    "id": "org-model-maintenance-and-viewing/HierarchyIndex",
    "model": "org-model-maintenance-and-viewing",
    "boundary": "org-model-maintenance-and-viewing#Org Model Maintenance",
    "name": "Hierarchy Index",
    "participant": "HierarchyIndex",
    "class": "HierarchyIndex",
    "class_source": "OrgDocument/orgModel/03/domain-model.md",
    "properties": [
     {
      "name": "processes",
      "type": "list",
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
      "name": "generatedAt",
      "type": "datetime",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": [],
    "owner": "MetadataRefresh",
    "placed_under": null,
    "home": null
   },
   {
    "id": "org-model-maintenance-and-viewing/OrgModelMapPage",
    "model": "org-model-maintenance-and-viewing",
    "boundary": "org-model-maintenance-and-viewing#Org Model Maintenance",
    "name": "Org Model Map Page",
    "participant": "OrgModelMapPage",
    "class": "OrgModelMapPage",
    "class_source": "OrgDocument/orgModel/domain-model.md",
    "properties": [],
    "operations": [],
    "owner": "Organization",
    "placed_under": null,
    "home": ""
   }
  ],
  "far_entities": [],
  "relationships": [
   {
    "id": "org-model-maintenance-and-viewing:HierarchyIndex->HierarchyMetadata:1",
    "model": "org-model-maintenance-and-viewing",
    "kind": "association",
    "label": "indexes",
    "source_class": "HierarchyIndex",
    "target_class": "HierarchyMetadata",
    "source_cardinality": "1",
    "target_cardinality": "1..*",
    "source_entity": "org-model-maintenance-and-viewing/HierarchyIndex",
    "target_entity": "org-model-maintenance-and-viewing/HierarchyMetadata",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "org-model-maintenance-and-viewing:OrgModelMapPage->HierarchyIndex:1",
    "model": "org-model-maintenance-and-viewing",
    "kind": "association",
    "label": "built from",
    "source_class": "OrgModelMapPage",
    "target_class": "HierarchyIndex",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "org-model-maintenance-and-viewing/OrgModelMapPage",
    "target_entity": "org-model-maintenance-and-viewing/HierarchyIndex",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "org-model-maintenance-and-viewing:ProjectAnalysis->OrgModel:1",
    "model": "org-model-maintenance-and-viewing",
    "kind": "association",
    "label": "changes",
    "source_class": "ProjectAnalysis",
    "target_class": "OrgModel",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "org-model-maintenance-and-viewing/ProjectAnalysis",
    "target_entity": "org-model-maintenance-and-viewing/OrgModel",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "organisation:DomainConcepts->OrgModel:1@org-model-maintenance-and-viewing",
    "model": "organisation",
    "kind": "association",
    "label": "aligned with",
    "source_class": "DomainConcepts",
    "target_class": "OrgModel",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": null,
    "target_entity": "org-model-maintenance-and-viewing/OrgModel",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "organisation:HierarchyMetadata->OrgModel:1@org-model-maintenance-and-viewing",
    "model": "organisation",
    "kind": "association",
    "label": "describes",
    "source_class": "HierarchyMetadata",
    "target_class": "OrgModel",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "org-model-maintenance-and-viewing/HierarchyMetadata",
    "target_entity": "org-model-maintenance-and-viewing/OrgModel",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "organisation:OrgModel->DomainConcepts:1@org-model-maintenance-and-viewing",
    "model": "organisation",
    "kind": "association",
    "label": "models",
    "source_class": "OrgModel",
    "target_class": "DomainConcepts",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "org-model-maintenance-and-viewing/OrgModel",
    "target_entity": null,
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "organisation:OrgModelMapPage->HierarchyMetadata:1@org-model-maintenance-and-viewing",
    "model": "organisation",
    "kind": "association",
    "label": "built from",
    "source_class": "OrgModelMapPage",
    "target_class": "HierarchyMetadata",
    "source_cardinality": null,
    "target_cardinality": null,
    "source_entity": "org-model-maintenance-and-viewing/OrgModelMapPage",
    "target_entity": "org-model-maintenance-and-viewing/HierarchyMetadata",
    "cross_boundary": false,
    "cross_model": false
   }
  ],
  "placeholders": [],
  "classes": [
   {
    "class": "HierarchyIndex",
    "properties": [
     {
      "name": "processes",
      "type": "list",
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
      "name": "generatedAt",
      "type": "datetime",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   },
   {
    "class": "ProjectAnalysis",
    "properties": [
     {
      "name": "projectId",
      "type": "string",
      "visibility": "public",
      "description": null
     },
     {
      "name": "domainAlignment",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "integrationPlan",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "acceptedChanges",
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
    "class": "DomainConcepts",
    "process": "org-model-maintenance-and-viewing",
    "model": "organisation"
   }
  ],
  "warnings": []
 },
 "scene": {
  "format": "process-navigator-level",
  "format_version": "2.0",
  "folder": "03",
  "scene": {
   "id": "03",
   "name": "Org Model Maintenance and Viewing",
   "process": "03",
   "level": 1,
   "path": "OrgDocument/orgModel/03/collaboration.md",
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
     "id": "AIAssistant",
     "label": "AI Assistant",
     "type": "boundary",
     "box": "Org Model Maintenance",
     "sub_scene": null,
     "figure": "boundary",
     "class": null
    },
    {
     "id": "ModelUpdate",
     "label": "Org Model Update",
     "type": "control",
     "box": "Org Model Maintenance",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "MetadataRefresh",
     "label": "Metadata Refresh",
     "type": "control",
     "box": "Org Model Maintenance",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "MapBuild",
     "label": "Map Build",
     "type": "control",
     "box": "Org Model Maintenance",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "ProjectAnalysis",
     "label": "Project Analysis",
     "type": "entity",
     "box": "Org Model Maintenance",
     "sub_scene": null,
     "figure": "entity",
     "class": "ProjectAnalysis"
    },
    {
     "id": "OrgModel",
     "label": "Org Model",
     "type": "entity",
     "box": "Org Model Maintenance",
     "sub_scene": null,
     "figure": "entity",
     "class": "OrgModel"
    },
    {
     "id": "HierarchyMetadata",
     "label": "Hierarchy Metadata",
     "type": "entity",
     "box": "Org Model Maintenance",
     "sub_scene": null,
     "figure": "entity",
     "class": "HierarchyMetadata"
    },
    {
     "id": "HierarchyIndex",
     "label": "Hierarchy Index",
     "type": "entity",
     "box": "Org Model Maintenance",
     "sub_scene": null,
     "figure": "entity",
     "class": "HierarchyIndex"
    },
    {
     "id": "OrgModelMapPage",
     "label": "Org Model Map Page",
     "type": "entity",
     "box": "Org Model Maintenance",
     "sub_scene": null,
     "figure": "entity",
     "class": "OrgModelMapPage"
    }
   ],
   "boxes": [
    {
     "label": "Org Model Maintenance",
     "participants": [
      "AIAssistant",
      "ModelUpdate",
      "MetadataRefresh",
      "MapBuild",
      "ProjectAnalysis",
      "OrgModel",
      "HierarchyMetadata",
      "HierarchyIndex",
      "OrgModelMapPage"
     ]
    }
   ],
   "steps": [
    {
     "from": "Developer",
     "to": "AIAssistant",
     "text": "Update the org model from a project",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 0,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "ModelUpdate",
     "text": "Apply accepted changes",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 1,
     "items": []
    },
    {
     "from": "ModelUpdate",
     "to": "ProjectAnalysis",
     "text": "Read alignment and integration plans",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 2,
     "items": [
      {
       "entity": "ProjectAnalysis",
       "class": "ProjectAnalysis",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "ModelUpdate",
     "to": "OrgModel",
     "text": "Update process, collaboration, domain model, vocabulary and test cases",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 3,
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
     "to": "MetadataRefresh",
     "text": "Refresh the hierarchy metadata",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 4,
     "items": []
    },
    {
     "from": "MetadataRefresh",
     "to": "OrgModel",
     "text": "Read every model folder",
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
     "from": "MetadataRefresh",
     "to": "HierarchyMetadata",
     "text": "Write per-process metadata",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 6,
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
     "from": "MetadataRefresh",
     "to": "HierarchyIndex",
     "text": "Write the index",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 7,
     "items": [
      {
       "entity": "HierarchyIndex",
       "class": "HierarchyIndex",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "MapBuild",
     "text": "Rebuild the map",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 8,
     "items": []
    },
    {
     "from": "MapBuild",
     "to": "HierarchyIndex",
     "text": "Read models and names",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 9,
     "items": [
      {
       "entity": "HierarchyIndex",
       "class": "HierarchyIndex",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "MapBuild",
     "to": "HierarchyMetadata",
     "text": "Read participants and classes",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 10,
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
     "from": "MapBuild",
     "to": "OrgModelMapPage",
     "text": "Write the single-file page",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 11,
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
     "to": "Developer",
     "text": "Page ready, with any warnings",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 12,
     "items": [
      {
       "entity": "OrgModel",
       "class": "OrgModel",
       "role": "carry",
       "written_at": 3
      },
      {
       "entity": "HierarchyMetadata",
       "class": "HierarchyMetadata",
       "role": "carry",
       "written_at": 6
      },
      {
       "entity": "HierarchyIndex",
       "class": "HierarchyIndex",
       "role": "carry",
       "written_at": 7
      },
      {
       "entity": "OrgModelMapPage",
       "class": "OrgModelMapPage",
       "role": "carry",
       "written_at": 11
      }
     ]
    },
    {
     "from": "Developer",
     "to": "OrgModelMapPage",
     "text": "Explore the updated model",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 13,
     "items": [
      {
       "entity": "OrgModelMapPage",
       "class": "OrgModelMapPage",
       "role": "in",
       "written_at": null
      }
     ]
    }
   ],
   "blocks": [],
   "documents": {
    "flow": {
     "path": "OrgDocument/orgModel/03/process.md",
     "text": "<!-- Identifier: P-03 -->\n\n# 03 - Org Model Maintenance and Viewing — Process Flow\n\n**Hierarchy Level**: 0\n\n```mermaid\nflowchart TD\n    A[Project finished, changes accepted] --> S1[1. Update the model documents]\n    S1 --> S2[2. Refresh the metadata and index]\n    S2 --> Q1{Invalid or old-naming models?}\n    Q1 -->|Yes| F[Fix the folders]\n    F --> S2\n    Q1 -->|No| S3[3. Build the map]\n    S3 --> Q2{Warnings?}\n    Q2 -->|Yes| S1\n    Q2 -->|No| S4[4. Explore the map]\n    S4 --> Z[Model current and viewable]\n```\n\n## Process Description\n\n### 1. Update the model documents\nApply the project's accepted changes to the affected models.\n\n**Skill**: edps-orgmodel-update. **Test cases**: [tc-maint-001](test-cases/tc-maint-001.md)\n\n### 2. Refresh the metadata and index\nRebuild each process's metadata and the tree's index from the folders.\n\n**Skill**: edps-hierarchy-management (build_metadata.py). **Test cases**: [tc-maint-002](test-cases/tc-maint-002.md)\n\n### 3. Build the map\nBuild the single-file map page from the refreshed metadata, and fix any warnings it reports.\n\n**Skill**: edps-org-model-map. **Test cases**: [tc-maint-003](test-cases/tc-maint-003.md)\n\n### 4. Explore the map\nOpen the page and check the changed models, entities and relationships.\n\n**Skill**: edps-org-model-map (the page). **Test cases**: [tc-maint-004](test-cases/tc-maint-004.md)\n"
    },
    "domain_model": {
     "path": "OrgDocument/orgModel/03/domain-model.md",
     "text": "<!-- Identifier: D-03 -->\n\n# 03 - Org Model Maintenance and Viewing — Domain Model\n\n**Hierarchy Level**: 0\n\nThe artifacts of the maintenance cycle. OrgModel, HierarchyMetadata and OrgModelMapPage are organization master data, used by this process and by process 01: they are defined in the [organization's domain model](../domain-model.md) and referenced here by name.\n\n## Domain Class Diagram\n\n```mermaid\nclassDiagram\n    class ProjectAnalysis:::entity {\n        +projectId: string\n        +domainAlignment: path\n        +integrationPlan: path\n        +acceptedChanges: list\n    }\n    class OrgModel:::entity\n    class HierarchyMetadata:::entity\n    class HierarchyIndex:::entity {\n        +processes: list\n        +models: list\n        +generatedAt: datetime\n    }\n    class OrgModelMapPage:::entity\n    ProjectAnalysis --> OrgModel : changes\n    HierarchyIndex \"1\" --> \"1..*\" HierarchyMetadata : indexes\n    OrgModelMapPage --> HierarchyIndex : built from\n\n    classDef actor fill:#e1f5fe\n    classDef entity fill:#f3e5f5\n    classDef enum fill:#fff3e0\n    classDef ai fill:#e8f5e8\n```\n\n## Entities\n\n| Class | What it is | Defined | Owner |\n|---|---|---|---|\n| ProjectAnalysis | A project's accepted changes | here | ProjectAnalysis |\n| HierarchyIndex | The tree's index | here | MetadataRefresh |\n\n## Relationships to Other Models\n\n- ProjectAnalysis is made of the IntegrationPlan and related plans of [01/06](../01/06/domain-model.md).\n- HierarchyMetadata **describes** OrgModel ([the organization's domain model](../domain-model.md)).\n\n## Business Rules\n\n1. Only accepted changes are applied.\n2. The metadata is refreshed after every change to the model documents, and before the map is built.\n3. A model's name comes from its main.md heading; to rename it, remove and rebuild its metadata file.\n4. The map is rebuilt, never edited by hand.\n"
    }
   }
  },
  "processes": [],
  "shared": [
   "HierarchyMetadata",
   "OrgModel",
   "OrgModelMapPage"
  ],
  "warnings": []
 }
};
