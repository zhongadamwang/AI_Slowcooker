<!-- Identifier: D-05-03 -->

# 03 - UI Prototyping Boundary — Domain Model

**Hierarchy Level**: 2

UIPrototype is this stage's folder; its parts are the classes below. **The other classes here are defined in [model 02's domain model](../../../02/domain-model.md)** (PRJ-10 DD-001), which the UI prototyping skills read. The diagram below repeats their key properties so this folder can be read on its own; model 02 is the authority, including its business rules. UIModel is defined in [05](../domain-model.md) and UIModelEntry in [05/02](../02/domain-model.md); they are drawn here by name only.

## Domain Class Diagram

```mermaid
classDiagram
    class UIModel:::entity
    class UIModelEntry:::entity
    class UIPrototype:::entity {
        +folder: path
        +screens: list
        +designDocument: path
        +feedbackLog: path
    }
    class ScreenInventory:::entity {
        +inventory_id: String
        +screens: Screen[]
    }
    class Screen:::entity {
        +screen_id: String
        +name: String
        +ui_model_ref: UIModelEntry
        +requirement_refs: String[]
    }
    class LayoutSpec:::entity {
        +spec_id: String
        +embedded_html: String
        +embedded_css: String
        +design_rationale: String[]
    }
    class InteractiveMockup:::entity {
        +mockup_id: String
        +file_path: String
        +clickable_transitions: String[]
    }
    class InteractionFlow:::entity {
        +flow_id: String
        +edges: String[]
        +consistency_status: String
    }
    class DesignDocument:::entity {
        +document_id: String
        +screens_summary: Screen[]
        +flows_summary: InteractionFlow[]
    }
    class FeedbackItem:::entity {
        +feedback_id: String
        +feedback_text: String
        +source_mode: String
        +change_management_ref: String
    }
    UIPrototype "1" *-- "1" ScreenInventory : screens
    UIPrototype "1" *-- "1" InteractionFlow : flows
    UIPrototype "1" *-- "1" DesignDocument : design document
    UIPrototype "1" *-- "0..*" FeedbackItem : feedback log
    ScreenInventory "1" --> "1..*" Screen : contains
    Screen "1" --> "1" LayoutSpec : has
    Screen "1" --> "1" InteractiveMockup : has
    InteractionFlow --> InteractiveMockup : checked against
    DesignDocument --> Screen : summarizes
    DesignDocument --> InteractionFlow : summarizes
    FeedbackItem "many" --> "1" Screen : concerns

    classDef actor fill:#e1f5fe
    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

## Entities

| Class | What it is | Defined | Owner |
|---|---|---|---|
| UIPrototype | The project's `artifacts/UI Prototype/` folder, holding the screens, flows, design document and feedback | here | InventoryGeneration |
| ScreenInventory | The list of screens | [model 02](../../../02/domain-model.md) | InventoryGeneration |
| Screen | One page of the prototype | [model 02](../../../02/domain-model.md) | ScreenInventory |
| LayoutSpec | A screen's layout with literal HTML and CSS | [model 02](../../../02/domain-model.md) | LayoutGeneration |
| InteractiveMockup | A screen's clickable page | [model 02](../../../02/domain-model.md) | MockupGeneration |
| InteractionFlow | The navigation and dialog transitions | [model 02](../../../02/domain-model.md) | FlowGeneration |
| DesignDocument | The consolidated design summary | [model 02](../../../02/domain-model.md) | DocumentAssembly |
| FeedbackItem | One piece of reviewer feedback | [model 02](../../../02/domain-model.md) | FeedbackDiscussion |

## Relationships to Other Models

- UIModel **holds** its UIModelEntry entries ([05](../domain-model.md)).
- UIPrototype **prototypes** UIModel ([05](../domain-model.md)).
- ScreenInventory **is derived from** UIModel ([05](../domain-model.md)).
- FeedbackItem **routes to** a change record of the Process, Change and Model Integration stage ([06](../../06/main.md)).
- Model 02 also defines Changelog, DesignSpecification, ComponentInventory, Aggregation and GateCheck, used by these skills but not participants here.
- Screen **traces to** UIModelEntry (stated in [05](../domain-model.md)).

## Business Rules

1. A screen never refers to a domain entity directly; it traces to a UI model entry.
2. Mockups are standalone HTML, CSS and JavaScript that open without a build step.
3. When a UI model entry changes, the dependent screens are regenerated with a changelog entry, not just flagged.
4. The interaction flows and the mockup's real transitions must match.
5. All feedback is recorded and routed to change management; in solo mode it is marked role-played.
