<!-- Identifier: D-05-03 -->

# 03 - UI Prototyping Boundary — Domain Model

**Hierarchy Level**: 2

UIPrototype is this stage's folder; its parts are the classes below. **Those parts (ScreenInventory, LayoutSpec, InteractiveMockup, InteractionFlow, DesignDocument, FeedbackItem, and Screen) are defined only in [process 02's domain model](../../../02/domain-model.md)** (PRJ-10 DD-001), which the UI prototyping skills read, with their attributes, relationships and business rules; they are drawn here by name only, for this stage's participants. UIModel is defined in [05](../domain-model.md).

## Domain Class Diagram

```mermaid
classDiagram
    class UIModel:::entity
    class UIPrototype:::entity {
        +folder: path
        +screens: list
        +designDocument: path
        +feedbackLog: path
    }
    class ScreenInventory:::entity
    class LayoutSpec:::entity
    class InteractiveMockup:::entity
    class InteractionFlow:::entity
    class DesignDocument:::entity
    class FeedbackItem:::entity
    UIPrototype "1" *-- "1" ScreenInventory : screens
    UIPrototype "1" *-- "1" InteractionFlow : flows
    UIPrototype "1" *-- "1" DesignDocument : design document
    UIPrototype "1" *-- "0..*" FeedbackItem : feedback log

    classDef actor fill:#e1f5fe
    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

## Entities

| Class | What it is | Defined | Owner |
|---|---|---|---|
| UIPrototype | The project's `artifacts/UI Prototype/` folder, holding the screens, flows, design document and feedback | here | InventoryGeneration |

## Relationships to Other Models

- UIPrototype **prototypes** UIModel ([05](../domain-model.md)).
- ScreenInventory **is derived from** UIModel ([05](../domain-model.md)).
- FeedbackItem **routes to** a change record of the Process, Change and Model Integration stage ([06](../../06/main.md)).
- Process 02 defines the prototype classes and their relationships (a screen has a layout and a mockup, the design document summarizes screens and flows, feedback concerns a screen), and also Changelog, DesignSpecification, ComponentInventory, Aggregation and GateCheck, used by these skills but not participants here.

## Business Rules

This model's rules are in [rules.md](rules.md): BR-035 to BR-039.
