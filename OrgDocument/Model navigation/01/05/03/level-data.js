/* Model navigation level data for 01/05/03: its map and scene data. Written by the build. */
((window.ModelNavigation = window.ModelNavigation || {}).levels = window.ModelNavigation.levels || {})["01/05/03"] = {
 "folder": "01/05/03",
 "map": {
  "format": "org-model-map-level",
  "format_version": "3.0",
  "folder": "01/05/03",
  "model": {
   "id": "edps-skill-development-process/UIPrototyping",
   "name": "UI Prototyping Boundary",
   "process": "edps-skill-development-process",
   "level": 3,
   "parent": "edps-skill-development-process/DesignVisualization",
   "children": [],
   "boundary": "edps-skill-development-process/DesignVisualization#Design and Visualization",
   "diagram": "OrgDocument/orgModel/01/05/03/collaboration.md",
   "domain_model": "OrgDocument/orgModel/01/05/03/domain-model.md",
   "boundaries": [
    "edps-skill-development-process/UIPrototyping#UI Prototyping"
   ],
   "entities": [
    "edps-skill-development-process/ScreenInventory",
    "edps-skill-development-process/LayoutSpec",
    "edps-skill-development-process/InteractiveMockup",
    "edps-skill-development-process/InteractionFlow",
    "edps-skill-development-process/DesignDocument",
    "edps-skill-development-process/FeedbackItem",
    "edps-skill-development-process/UIModel"
   ],
   "placeholders": [],
   "linked_models": [
    "01/05"
   ],
   "child_boundaries": {}
  },
  "boundaries": [
   {
    "id": "edps-skill-development-process/UIPrototyping#UI Prototyping",
    "model": "edps-skill-development-process/UIPrototyping",
    "label": "UI Prototyping",
    "color": null,
    "entities": [
     "edps-skill-development-process/ScreenInventory",
     "edps-skill-development-process/LayoutSpec",
     "edps-skill-development-process/InteractiveMockup",
     "edps-skill-development-process/InteractionFlow",
     "edps-skill-development-process/DesignDocument",
     "edps-skill-development-process/FeedbackItem",
     "edps-skill-development-process/UIModel"
    ],
    "participant_count": 12
   }
  ],
  "entities": [
   {
    "id": "edps-skill-development-process/ScreenInventory",
    "model": "edps-skill-development-process/UIPrototyping",
    "boundary": "edps-skill-development-process/UIPrototyping#UI Prototyping",
    "name": "Screen Inventory",
    "participant": "ScreenInventory",
    "class": "ScreenInventory",
    "class_source": "OrgDocument/orgModel/01/05/03/domain-model.md",
    "properties": [],
    "operations": [],
    "owner": null,
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/LayoutSpec",
    "model": "edps-skill-development-process/UIPrototyping",
    "boundary": "edps-skill-development-process/UIPrototyping#UI Prototyping",
    "name": "Layout Spec",
    "participant": "LayoutSpec",
    "class": "LayoutSpec",
    "class_source": "OrgDocument/orgModel/01/05/03/domain-model.md",
    "properties": [],
    "operations": [],
    "owner": null,
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/InteractiveMockup",
    "model": "edps-skill-development-process/UIPrototyping",
    "boundary": "edps-skill-development-process/UIPrototyping#UI Prototyping",
    "name": "Interactive Mockup",
    "participant": "InteractiveMockup",
    "class": "InteractiveMockup",
    "class_source": "OrgDocument/orgModel/01/05/03/domain-model.md",
    "properties": [],
    "operations": [],
    "owner": null,
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/InteractionFlow",
    "model": "edps-skill-development-process/UIPrototyping",
    "boundary": "edps-skill-development-process/UIPrototyping#UI Prototyping",
    "name": "Interaction Flow",
    "participant": "InteractionFlow",
    "class": "InteractionFlow",
    "class_source": "OrgDocument/orgModel/01/05/03/domain-model.md",
    "properties": [],
    "operations": [],
    "owner": null,
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/DesignDocument",
    "model": "edps-skill-development-process/UIPrototyping",
    "boundary": "edps-skill-development-process/UIPrototyping#UI Prototyping",
    "name": "Design Document",
    "participant": "DesignDocument",
    "class": "DesignDocument",
    "class_source": "OrgDocument/orgModel/01/05/03/domain-model.md",
    "properties": [],
    "operations": [],
    "owner": null,
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/FeedbackItem",
    "model": "edps-skill-development-process/UIPrototyping",
    "boundary": "edps-skill-development-process/UIPrototyping#UI Prototyping",
    "name": "Feedback Item",
    "participant": "FeedbackItem",
    "class": "FeedbackItem",
    "class_source": "OrgDocument/orgModel/01/05/03/domain-model.md",
    "properties": [],
    "operations": [],
    "owner": null,
    "placed_under": null,
    "home": null
   },
   {
    "id": "edps-skill-development-process/UIModel",
    "model": "edps-skill-development-process/UIPrototyping",
    "boundary": "edps-skill-development-process/UIPrototyping#UI Prototyping",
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
    "id": "edps-skill-development-process/ModelFolder",
    "model": "edps-skill-development-process/DesignVisualization",
    "name": "Model Folder",
    "class": "ModelFolder"
   }
  ],
  "relationships": [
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
    "cross_boundary": false,
    "cross_model": false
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
    "id": "edps-skill-development-process/UIPrototyping:UIPrototype->DesignDocument:1",
    "model": "edps-skill-development-process/UIPrototyping",
    "kind": "composition",
    "label": "design document",
    "source_class": "UIPrototype",
    "target_class": "DesignDocument",
    "source_cardinality": "1",
    "target_cardinality": "1",
    "source_entity": null,
    "target_entity": "edps-skill-development-process/DesignDocument",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/UIPrototyping:UIPrototype->FeedbackItem:1",
    "model": "edps-skill-development-process/UIPrototyping",
    "kind": "composition",
    "label": "feedback log",
    "source_class": "UIPrototype",
    "target_class": "FeedbackItem",
    "source_cardinality": "1",
    "target_cardinality": "0..*",
    "source_entity": null,
    "target_entity": "edps-skill-development-process/FeedbackItem",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/UIPrototyping:UIPrototype->InteractionFlow:1",
    "model": "edps-skill-development-process/UIPrototyping",
    "kind": "composition",
    "label": "flows",
    "source_class": "UIPrototype",
    "target_class": "InteractionFlow",
    "source_cardinality": "1",
    "target_cardinality": "1",
    "source_entity": null,
    "target_entity": "edps-skill-development-process/InteractionFlow",
    "cross_boundary": false,
    "cross_model": false
   },
   {
    "id": "edps-skill-development-process/UIPrototyping:UIPrototype->ScreenInventory:1",
    "model": "edps-skill-development-process/UIPrototyping",
    "kind": "composition",
    "label": "screens",
    "source_class": "UIPrototype",
    "target_class": "ScreenInventory",
    "source_cardinality": "1",
    "target_cardinality": "1",
    "source_entity": null,
    "target_entity": "edps-skill-development-process/ScreenInventory",
    "cross_boundary": false,
    "cross_model": false
   }
  ],
  "placeholders": [],
  "classes": [
   {
    "class": "UIPrototype",
    "properties": [
     {
      "name": "folder",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "screens",
      "type": "list",
      "visibility": "public",
      "description": null
     },
     {
      "name": "designDocument",
      "type": "path",
      "visibility": "public",
      "description": null
     },
     {
      "name": "feedbackLog",
      "type": "path",
      "visibility": "public",
      "description": null
     }
    ],
    "operations": []
   }
  ],
  "class_homes": [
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
  "folder": "01/05/03",
  "scene": {
   "id": "01/05/03",
   "name": "UI Prototyping Boundary",
   "process": "01",
   "level": 3,
   "path": "OrgDocument/orgModel/01/05/03/collaboration.md",
   "parent": {
    "scene": "01/05",
    "participant": "UIPrototyping"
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
     "id": "UIPrototyping",
     "label": "UI Prototyping",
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
     "box": "UI Prototyping",
     "sub_scene": null,
     "figure": "boundary",
     "class": null
    },
    {
     "id": "InventoryGeneration",
     "label": "Inventory Generation",
     "type": "control",
     "box": "UI Prototyping",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "LayoutGeneration",
     "label": "Layout Generation",
     "type": "control",
     "box": "UI Prototyping",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "MockupGeneration",
     "label": "Mockup Generation",
     "type": "control",
     "box": "UI Prototyping",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "FlowGeneration",
     "label": "Flow Generation",
     "type": "control",
     "box": "UI Prototyping",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "DocumentAssembly",
     "label": "Document Assembly",
     "type": "control",
     "box": "UI Prototyping",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "FeedbackDiscussion",
     "label": "Feedback Discussion",
     "type": "control",
     "box": "UI Prototyping",
     "sub_scene": null,
     "figure": "control",
     "class": null
    },
    {
     "id": "UIModel",
     "label": "UI Model",
     "type": "entity",
     "box": "UI Prototyping",
     "sub_scene": null,
     "figure": "entity",
     "class": "UIModel"
    },
    {
     "id": "ScreenInventory",
     "label": "Screen Inventory",
     "type": "entity",
     "box": "UI Prototyping",
     "sub_scene": null,
     "figure": "entity",
     "class": "ScreenInventory"
    },
    {
     "id": "LayoutSpec",
     "label": "Layout Spec",
     "type": "entity",
     "box": "UI Prototyping",
     "sub_scene": null,
     "figure": "entity",
     "class": "LayoutSpec"
    },
    {
     "id": "InteractiveMockup",
     "label": "Interactive Mockup",
     "type": "entity",
     "box": "UI Prototyping",
     "sub_scene": null,
     "figure": "entity",
     "class": "InteractiveMockup"
    },
    {
     "id": "InteractionFlow",
     "label": "Interaction Flow",
     "type": "entity",
     "box": "UI Prototyping",
     "sub_scene": null,
     "figure": "entity",
     "class": "InteractionFlow"
    },
    {
     "id": "DesignDocument",
     "label": "Design Document",
     "type": "entity",
     "box": "UI Prototyping",
     "sub_scene": null,
     "figure": "entity",
     "class": "DesignDocument"
    },
    {
     "id": "FeedbackItem",
     "label": "Feedback Item",
     "type": "entity",
     "box": "UI Prototyping",
     "sub_scene": null,
     "figure": "entity",
     "class": "FeedbackItem"
    }
   ],
   "boxes": [
    {
     "label": "UI Prototyping",
     "participants": [
      "AIAssistant",
      "InventoryGeneration",
      "LayoutGeneration",
      "MockupGeneration",
      "FlowGeneration",
      "DocumentAssembly",
      "FeedbackDiscussion",
      "UIModel",
      "ScreenInventory",
      "LayoutSpec",
      "InteractiveMockup",
      "InteractionFlow",
      "DesignDocument",
      "FeedbackItem"
     ]
    }
   ],
   "steps": [
    {
     "from": "Developer",
     "to": "UIPrototyping",
     "text": "Prototype the screens for a boundary",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 0,
     "items": []
    },
    {
     "from": "UIPrototyping",
     "to": "AIAssistant",
     "text": "Prototype the screens for a boundary",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 1,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "InventoryGeneration",
     "text": "List the screens",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 2,
     "items": []
    },
    {
     "from": "InventoryGeneration",
     "to": "UIModel",
     "text": "Read the UI model entries",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 3,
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
     "from": "InventoryGeneration",
     "to": "ScreenInventory",
     "text": "Write the screens",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 4,
     "items": [
      {
       "entity": "ScreenInventory",
       "class": "ScreenInventory",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "LayoutGeneration",
     "text": "Specify the layout",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 5,
     "items": []
    },
    {
     "from": "LayoutGeneration",
     "to": "LayoutSpec",
     "text": "Write HTML, CSS and rationale",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 6,
     "items": [
      {
       "entity": "LayoutSpec",
       "class": "LayoutSpec",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "MockupGeneration",
     "text": "Build the clickable page",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 7,
     "items": []
    },
    {
     "from": "MockupGeneration",
     "to": "InteractiveMockup",
     "text": "Write the page",
     "arrow": "->>",
     "kind": "request",
     "block": "b1",
     "branch": 0,
     "n": 8,
     "items": [
      {
       "entity": "InteractiveMockup",
       "class": "InteractiveMockup",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "FlowGeneration",
     "text": "Draw the interaction flows",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 9,
     "items": []
    },
    {
     "from": "FlowGeneration",
     "to": "InteractiveMockup",
     "text": "Read the transitions",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 10,
     "items": [
      {
       "entity": "InteractiveMockup",
       "class": "InteractiveMockup",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "FlowGeneration",
     "to": "InteractionFlow",
     "text": "Write the flows",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 11,
     "items": [
      {
       "entity": "InteractionFlow",
       "class": "InteractionFlow",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "DocumentAssembly",
     "text": "Assemble the design document",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 12,
     "items": []
    },
    {
     "from": "DocumentAssembly",
     "to": "ScreenInventory",
     "text": "Read the screens",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 13,
     "items": [
      {
       "entity": "ScreenInventory",
       "class": "ScreenInventory",
       "role": "in",
       "written_at": null
      }
     ]
    },
    {
     "from": "DocumentAssembly",
     "to": "DesignDocument",
     "text": "Write the summary and guide",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 14,
     "items": [
      {
       "entity": "DesignDocument",
       "class": "DesignDocument",
       "role": "out",
       "written_at": null
      }
     ]
    },
    {
     "from": "AIAssistant",
     "to": "UIPrototyping",
     "text": "Prototype ready",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 15,
     "items": [
      {
       "entity": "ScreenInventory",
       "class": "ScreenInventory",
       "role": "carry",
       "written_at": 4
      },
      {
       "entity": "LayoutSpec",
       "class": "LayoutSpec",
       "role": "carry",
       "written_at": 6
      },
      {
       "entity": "InteractiveMockup",
       "class": "InteractiveMockup",
       "role": "carry",
       "written_at": 8
      },
      {
       "entity": "InteractionFlow",
       "class": "InteractionFlow",
       "role": "carry",
       "written_at": 11
      },
      {
       "entity": "DesignDocument",
       "class": "DesignDocument",
       "role": "carry",
       "written_at": 14
      }
     ]
    },
    {
     "from": "UIPrototyping",
     "to": "Developer",
     "text": "Prototype ready",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 16,
     "items": [
      {
       "entity": "ScreenInventory",
       "class": "ScreenInventory",
       "role": "carry",
       "written_at": 4
      },
      {
       "entity": "LayoutSpec",
       "class": "LayoutSpec",
       "role": "carry",
       "written_at": 6
      },
      {
       "entity": "InteractiveMockup",
       "class": "InteractiveMockup",
       "role": "carry",
       "written_at": 8
      },
      {
       "entity": "InteractionFlow",
       "class": "InteractionFlow",
       "role": "carry",
       "written_at": 11
      },
      {
       "entity": "DesignDocument",
       "class": "DesignDocument",
       "role": "carry",
       "written_at": 14
      }
     ]
    },
    {
     "from": "Developer",
     "to": "ProjectOwner",
     "text": "Walk through the mockup",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 17,
     "items": []
    },
    {
     "from": "ProjectOwner",
     "to": "Developer",
     "text": "Feedback",
     "arrow": "-->>",
     "kind": "reply",
     "block": null,
     "branch": null,
     "n": 18,
     "items": []
    },
    {
     "from": "Developer",
     "to": "UIPrototyping",
     "text": "Record the feedback",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 19,
     "items": []
    },
    {
     "from": "UIPrototyping",
     "to": "AIAssistant",
     "text": "Record the feedback",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 20,
     "items": []
    },
    {
     "from": "AIAssistant",
     "to": "FeedbackDiscussion",
     "text": "Capture and route the feedback",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 21,
     "items": []
    },
    {
     "from": "FeedbackDiscussion",
     "to": "FeedbackItem",
     "text": "Log each item with its screen",
     "arrow": "->>",
     "kind": "request",
     "block": null,
     "branch": null,
     "n": 22,
     "items": [
      {
       "entity": "FeedbackItem",
       "class": "FeedbackItem",
       "role": "out",
       "written_at": null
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
       "label": "Each screen",
       "first": 5,
       "last": 8
      }
     ]
    }
   ],
   "documents": {
    "flow": {
     "path": "OrgDocument/orgModel/01/05/03/process.md",
     "text": "<!-- Identifier: P-05-03 -->\n\n# 03 - UI Prototyping Boundary — Process Flow\n\n**Hierarchy Level**: 2\n\n```mermaid\nflowchart TD\n    A[UI model aligned] --> S1[1. Generate the screen inventory]\n    S1 --> S2[2. Specify each screen's layout]\n    S2 --> S3[3. Build each screen's mockup]\n    S3 --> S4[4. Draw the interaction flows]\n    S4 --> Q1{Flows match the mockup?}\n    Q1 -->|No| S3\n    Q1 -->|Yes| S5[5. Assemble the design document]\n    S5 --> S6[6. Walk through and capture feedback]\n    S6 --> Q2{Changes accepted?}\n    Q2 -->|Yes| S2\n    Q2 -->|No| Z[Prototype agreed]\n```\n\n## Process Description\n\n### 1. Generate the screen inventory\nList the screens, each traced to a UI model entry and its requirements.\n\n**Skill**: edps-screen-generateinventory. **Test cases**: [tc-proto-001](test-cases/tc-proto-001.md)\n\n### 2. Specify each screen's layout\nWrite a layout spec with literal HTML and CSS, shared design tokens and the rationale.\n\n**Skill**: edps-screen-generatelayout. **Test cases**: [tc-proto-002](test-cases/tc-proto-002.md)\n\n### 3. Build each screen's mockup\nWrite a standalone clickable page with working navigation and dialogs.\n\n**Skill**: edps-screen-generatemockup. **Test cases**: [tc-proto-003](test-cases/tc-proto-003.md)\n\n### 4. Draw the interaction flows\nDraw the navigation and dialog transitions and check them against the mockup.\n\n**Skill**: edps-screen-generateflow. **Test cases**: [tc-proto-004](test-cases/tc-proto-004.md)\n\n### 5. Assemble the design document\nSummarize the screens, flows and components, with a guide to the prototype.\n\n**Skill**: edps-screen-assembledocument. **Test cases**: [tc-proto-005](test-cases/tc-proto-005.md)\n\n### 6. Walk through and capture feedback\nReview the mockup with the Project Owner and log each piece of feedback with its change record.\n\n**Skill**: edps-screen-discussfeedback. **Test cases**: [tc-proto-006](test-cases/tc-proto-006.md)\n"
    },
    "domain_model": {
     "path": "OrgDocument/orgModel/01/05/03/domain-model.md",
     "text": "<!-- Identifier: D-05-03 -->\n\n# 03 - UI Prototyping Boundary — Domain Model\n\n**Hierarchy Level**: 2\n\nUIPrototype is this stage's folder; its parts are the classes below. **Those parts (ScreenInventory, LayoutSpec, InteractiveMockup, InteractionFlow, DesignDocument, FeedbackItem, and Screen) are defined only in [process 02's domain model](../../../02/domain-model.md)** (PRJ-10 DD-001), which the UI prototyping skills read, with their attributes, relationships and business rules; they are drawn here by name only, for this stage's participants. UIModel is defined in [05](../domain-model.md).\n\n## Domain Class Diagram\n\n```mermaid\nclassDiagram\n    class UIModel:::entity\n    class UIPrototype:::entity {\n        +folder: path\n        +screens: list\n        +designDocument: path\n        +feedbackLog: path\n    }\n    class ScreenInventory:::entity\n    class LayoutSpec:::entity\n    class InteractiveMockup:::entity\n    class InteractionFlow:::entity\n    class DesignDocument:::entity\n    class FeedbackItem:::entity\n    UIPrototype \"1\" *-- \"1\" ScreenInventory : screens\n    UIPrototype \"1\" *-- \"1\" InteractionFlow : flows\n    UIPrototype \"1\" *-- \"1\" DesignDocument : design document\n    UIPrototype \"1\" *-- \"0..*\" FeedbackItem : feedback log\n\n    classDef actor fill:#e1f5fe\n    classDef entity fill:#f3e5f5\n    classDef enum fill:#fff3e0\n    classDef ai fill:#e8f5e8\n```\n\n## Entities\n\n| Class | What it is | Defined | Owner |\n|---|---|---|---|\n| UIPrototype | The project's `artifacts/UI Prototype/` folder, holding the screens, flows, design document and feedback | here | InventoryGeneration |\n\n## Relationships to Other Models\n\n- UIPrototype **prototypes** UIModel ([05](../domain-model.md)).\n- ScreenInventory **is derived from** UIModel ([05](../domain-model.md)).\n- FeedbackItem **routes to** a change record of the Process, Change and Model Integration stage ([06](../../06/main.md)).\n- Process 02 defines the prototype classes and their relationships (a screen has a layout and a mockup, the design document summarizes screens and flows, feedback concerns a screen), and also Changelog, DesignSpecification, ComponentInventory, Aggregation and GateCheck, used by these skills but not participants here.\n\n## Business Rules\n\n1. A screen never refers to a domain entity directly; it traces to a UI model entry.\n2. Mockups are standalone HTML, CSS and JavaScript that open without a build step.\n3. When a UI model entry changes, the dependent screens are regenerated with a changelog entry, not just flagged.\n4. The interaction flows and the mockup's real transitions must match.\n5. All feedback is recorded and routed to change management; in solo mode it is marked role-played.\n"
    }
   }
  },
  "processes": [],
  "shared": [],
  "warnings": []
 }
};
