<!-- Identifier: D-05-01 -->

# 01 - Process Modeling and Hierarchy Boundary — Domain Model

**Hierarchy Level**: 2

The artifacts this process writes and reads. HierarchyMetadata and OrgModelMapPage are organization master data, defined in the [organization's domain model](../../../domain-model.md) and referenced here by name, since process 03 uses them too. ProcessNode keeps the properties it had in model 01 before PRJ-10.

## Domain Class Diagram

```mermaid
classDiagram
    class DomainConcepts:::entity
    class CollaborationDiagram:::entity {
        +path: path
        +participants: list
        +boxBoundaries: list
        +messages: list
        +decompositions: list
    }
    class BoundaryValidationReport:::entity {
        +overallStatus: string
        +mode: string
        +ruleResults: list
    }
    class ModelFolder:::entity
    class HierarchyMetadata:::entity
    class ProcessNode:::entity {
        +nodeId: string
        +label: string
        +type: ParticipantStereotype
        +status: string
        +folder: path
        +complexityMetrics: object
    }
    class MigrationReport:::entity {
        +mode: string
        +renames: list
        +rewrittenLinks: list
    }
    class OrgModelMapPage:::entity
    class ParticipantStereotype:::enum {
        <<enumeration>>
        ACTOR
        BOUNDARY
        CONTROL
        ENTITY
    }
    CollaborationDiagram --> DomainConcepts : drawn from
    BoundaryValidationReport --> CollaborationDiagram : checks
    HierarchyMetadata "1" *-- "1..*" ProcessNode : nodes
    ProcessNode --> ParticipantStereotype : typed as

    classDef actor fill:#e1f5fe
    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

## Entities

| Class | What it is | Defined | Owner |
|---|---|---|---|
| CollaborationDiagram | A model folder's collaboration diagram | here | DiagramGeneration |
| BoundaryValidationReport | VR-1 to VR-4 results | here | DiagramGeneration |
| ProcessNode | One participant in the metadata (kept from model 01) | here | HierarchyMetadata |
| MigrationReport | Preview or report of a conversion | here | MigrationTools |
| ParticipantStereotype | Actor, boundary, control or entity (kept from model 01) | here | CollaborationDiagram |

## Lifecycles

### ProcessNode

```mermaid
stateDiagram-v2
    [*] --> Available : (recorded from the collaboration diagram)
    Available --> Decomposed : (its sub-model folder is created)
    Available --> Leaf : (ruled a leaf, or out of scope)
    Leaf --> Decomposed : (decomposed after all)
    Decomposed --> [*]
    Leaf --> [*]
```

## Relationships to Other Models

- HierarchyMetadata **describes** OrgModel ([the organization's domain model](../../../domain-model.md)).
- CollaborationDiagram **is drawn from** DomainConcepts ([the organization's domain model](../../../domain-model.md)).
- The Compliance and Validation stage ([07](../../07/main.md)) reads BoundaryValidationReport.
- ModelFolder **holds** CollaborationDiagram (stated in [05](../domain-model.md)).
- ProcessNode **is decomposed into** a ModelFolder (stated in [05](../domain-model.md)).
- MigrationReport **renames** ModelFolder (stated in [05](../domain-model.md)).

## Business Rules

1. Only a control participant may be decomposed (VR-3).
2. Exactly one external actor sends into a boundary (VR-1), and its first message lands on a boundary participant (VR-2).
3. A boundary's participants should share one concern (VR-4, a warning only).
4. Folders are named by number only; a model's name comes from its main.md heading.
5. A filled document is never overwritten by a stub generator without confirmation (Content Guard).
6. The metadata is refreshed before the map is built.
