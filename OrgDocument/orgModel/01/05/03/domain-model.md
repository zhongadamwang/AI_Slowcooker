<!-- Identifier: D-05-03 -->

# 03 - UI Prototyping Boundary — Domain Model

**Hierarchy Level**: 2

**All classes here are defined in [model 02's domain model](../../../02/domain-model.md)** (PRJ-10 DD-001), which the UI prototyping skills read. The diagram below repeats their key properties so this folder can be read on its own; model 02 is the authority, including its business rules.

## Domain Class Diagram

```mermaid
classDiagram
    class UIModel:::entity {
        +model_id: String
        +entries: UIModelEntry[]
    }
    class UIModelEntry:::entity {
        +entry_id: String
        +ui_concept_name: String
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
    ScreenInventory "1" --> "1..*" Screen : contains
    ScreenInventory --> UIModel : derived from
    Screen "many" --> "1" UIModelEntry : traces to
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
| UIModel | A boundary's UI model | [model 02](../../../02/domain-model.md) | InventoryGeneration |
| UIModelEntry | One UI-facing concept | [model 02](../../../02/domain-model.md) | InventoryGeneration |
| ScreenInventory | The list of screens | [model 02](../../../02/domain-model.md) | InventoryGeneration |
| Screen | One page of the prototype | [model 02](../../../02/domain-model.md) | ScreenInventory |
| LayoutSpec | A screen's layout with literal HTML and CSS | [model 02](../../../02/domain-model.md) | LayoutGeneration |
| InteractiveMockup | A screen's clickable page | [model 02](../../../02/domain-model.md) | MockupGeneration |
| InteractionFlow | The navigation and dialog transitions | [model 02](../../../02/domain-model.md) | FlowGeneration |
| DesignDocument | The consolidated design summary | [model 02](../../../02/domain-model.md) | DocumentAssembly |
| FeedbackItem | One piece of reviewer feedback | [model 02](../../../02/domain-model.md) | FeedbackDiscussion |

## Carry-Down Exclusions

| Class | Reason |
|---|---|
| UIPrototype | Refined here into ScreenInventory, LayoutSpec, InteractiveMockup, InteractionFlow and DesignDocument |

## Relationships to Other Models

- UIModel **holds** its UIModelEntry entries ([05/02](../02/domain-model.md)).
- ScreenInventory **is derived from** UIModel ([05/02](../02/domain-model.md)).
- FeedbackItem **routes to** a change record of the Process, Change and Model Integration stage ([06](../../06/main.md)).
- Model 02 also defines Changelog, DesignSpecification, ComponentInventory, Aggregation and GateCheck, used by these skills but not participants here.

## Business Rules

1. A screen never refers to a domain entity directly; it traces to a UI model entry.
2. Mockups are standalone HTML, CSS and JavaScript that open without a build step.
3. When a UI model entry changes, the dependent screens are regenerated with a changelog entry, not just flagged.
4. The interaction flows and the mockup's real transitions must match.
5. All feedback is recorded and routed to change management; in solo mode it is marked role-played.
