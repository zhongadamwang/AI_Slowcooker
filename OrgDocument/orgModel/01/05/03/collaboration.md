<!-- Identifier: C-05-03 -->

# 03 - UI Prototyping Boundary — Level 2

**Parent Process**: [05 - Design and Visualization Boundary](../collaboration.md)
**Hierarchy Level**: 2
**Decomposed From**: `UIPrototyping` (05 - Design and Visualization Boundary)
**Diagram Status**: Generated 2026-12-13 (PRJ-10 T06)
**Source Requirements**: PRJ-10 R-014 to R-019, R-025 to R-028; [target structure](../../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md) section 4

## Participants

- **Developer** (actor): Runs the iteration project and asks for this work through UI Prototyping.
- **UI Prototyping** (actor): The parent skill group in [01/05](../collaboration.md). It passes the Developer's requests to the AI Assistant and the results back (edps-hierarchy-validation HV-2; PRJ-10 DD-008).
- **Project Owner** (actor): Reviews the mockup and gives feedback through the Developer; role-played in solo mode.
- **AI Assistant** (boundary): The role that runs the skills for the Developer (DD-003).
- **Inventory Generation** (control): `edps-screen-generateinventory`.
- **Layout Generation** (control): `edps-screen-generatelayout`.
- **Mockup Generation** (control): `edps-screen-generatemockup`.
- **Flow Generation** (control): `edps-screen-generateflow`.
- **Document Assembly** (control): `edps-screen-assembledocument`.
- **Feedback Discussion** (control): `edps-screen-discussfeedback`.
- **UI Model** (entity): The boundary's UI model (05/02).
- **Screen Inventory** (entity): `screen-inventory.md/.json`.
- **Layout Spec** (entity): `SCR-###/layout-spec.md`.
- **Interactive Mockup** (entity): `SCR-###/mockup.html`.
- **Interaction Flow** (entity): `interaction-flows.md`.
- **Design Document** (entity): `design-document.md/.json`.
- **Feedback Item** (entity): An entry in `feedback-log.md`.

## Interaction Diagram

```mermaid
sequenceDiagram
    %% Stereotypes: Developer=actor, ProjectOwner=actor, UIPrototyping=actor | AIAssistant=boundary | InventoryGeneration=control, LayoutGeneration=control, MockupGeneration=control, FlowGeneration=control, DocumentAssembly=control, FeedbackDiscussion=control | UIModel=entity, ScreenInventory=entity, LayoutSpec=entity, InteractiveMockup=entity, InteractionFlow=entity, DesignDocument=entity, FeedbackItem=entity
    participant Developer@{ "type": "actor", "label": "Developer" }
    participant ProjectOwner@{ "type": "actor", "label": "Project Owner" }
    participant UIPrototyping@{ "type": "actor", "label": "UI Prototyping" }

    box UI Prototyping
        participant AIAssistant@{ "type": "boundary", "label": "AI Assistant" }
        participant InventoryGeneration@{ "type": "control", "label": "Inventory Generation" }
        %% Disposition: InventoryGeneration → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant LayoutGeneration@{ "type": "control", "label": "Layout Generation" }
        %% Disposition: LayoutGeneration → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant MockupGeneration@{ "type": "control", "label": "Mockup Generation" }
        %% Disposition: MockupGeneration → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant FlowGeneration@{ "type": "control", "label": "Flow Generation" }
        %% Disposition: FlowGeneration → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant DocumentAssembly@{ "type": "control", "label": "Document Assembly" }
        %% Disposition: DocumentAssembly → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant FeedbackDiscussion@{ "type": "control", "label": "Feedback Discussion" }
        %% Disposition: FeedbackDiscussion → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant UIModel@{ "type": "entity", "label": "UI Model" }
        participant ScreenInventory@{ "type": "entity", "label": "Screen Inventory" }
        participant LayoutSpec@{ "type": "entity", "label": "Layout Spec" }
        participant InteractiveMockup@{ "type": "entity", "label": "Interactive Mockup" }
        participant InteractionFlow@{ "type": "entity", "label": "Interaction Flow" }
        participant DesignDocument@{ "type": "entity", "label": "Design Document" }
        participant FeedbackItem@{ "type": "entity", "label": "Feedback Item" }
    end

    Developer->>UIPrototyping: Prototype the screens for a boundary
    UIPrototyping->>AIAssistant: Prototype the screens for a boundary
    AIAssistant->>InventoryGeneration: List the screens
    InventoryGeneration->>UIModel: Read the UI model entries
    InventoryGeneration->>ScreenInventory: Write the screens
    loop Each screen
        AIAssistant->>LayoutGeneration: Specify the layout
        LayoutGeneration->>LayoutSpec: Write HTML, CSS and rationale
        AIAssistant->>MockupGeneration: Build the clickable page
        MockupGeneration->>InteractiveMockup: Write the page
    end
    AIAssistant->>FlowGeneration: Draw the interaction flows
    FlowGeneration->>InteractiveMockup: Read the transitions
    FlowGeneration->>InteractionFlow: Write the flows
    AIAssistant->>DocumentAssembly: Assemble the design document
    DocumentAssembly->>ScreenInventory: Read the screens
    DocumentAssembly->>DesignDocument: Write the summary and guide
    AIAssistant-->>UIPrototyping: Prototype ready
    UIPrototyping-->>Developer: Prototype ready
    Developer->>ProjectOwner: Walk through the mockup
    ProjectOwner-->>Developer: Feedback
    Developer->>UIPrototyping: Record the feedback
    UIPrototyping->>AIAssistant: Record the feedback
    AIAssistant->>FeedbackDiscussion: Capture and route the feedback
    FeedbackDiscussion->>FeedbackItem: Log each item with its screen
```

## Key Interactions

- The Developer's requests reach this level through **UI Prototyping**, the parent skill group, which hands them to the AI Assistant (HV-2).
- The screens trace to **UI model entries**, never to domain entities directly.
- **Feedback** goes to `edps-change-management` and, once accepted, the affected screens are regenerated with a changelog entry.
- The Project Owner never talks to the AI Assistant directly; the Developer relays the walkthrough (VR-1).
