<!-- Identifier: D-05-01 -->

# 01 - Process Modeling and Hierarchy Boundary — Domain Model

**Hierarchy Level**: 2

The artifacts this process writes and reads. HierarchyMetadata and ProcessNode keep the properties they had in model 01 before PRJ-10.

## Domain Class Diagram

```mermaid
classDiagram
    class DomainConcepts:::entity {
        +entities: list
        +relationships: list
    }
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
    class ModelFolder:::entity {
        +number: string
        +level: int
        +name: string
        +boundaryType: string
        +documents: list
    }
    class HierarchyMetadata:::entity {
        +rootProcess: string
        +schemaVersion: string
        +nodes: ProcessNode[]
        +hierarchyStatistics: object
        +lastUpdated: date
    }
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
    class OrgModelMapPage:::entity {
        +path: path
        +models: list
        +entities: list
        +warnings: list
    }
    class ParticipantStereotype:::enum {
        <<enumeration>>
        ACTOR
        BOUNDARY
        CONTROL
        ENTITY
    }
    CollaborationDiagram --> DomainConcepts : drawn from
    BoundaryValidationReport --> CollaborationDiagram : checks
    ModelFolder "1" *-- "1" CollaborationDiagram : holds
    ModelFolder "1" *-- "0..*" ModelFolder : sub-models
    HierarchyMetadata "1" *-- "1..*" ProcessNode : nodes
    ProcessNode --> ModelFolder : decomposed into
    ProcessNode --> ParticipantStereotype : typed as
    MigrationReport --> ModelFolder : renames
    OrgModelMapPage --> HierarchyMetadata : built from

    classDef actor fill:#e1f5fe
    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

## Entities

| Class | What it is | Defined | Owner |
|---|---|---|---|
| DomainConcepts | The project's concepts (summary; full class in model 01) | [model 01](../../domain-model.md) | DiagramGeneration |
| CollaborationDiagram | A model folder's collaboration diagram | here | DiagramGeneration |
| BoundaryValidationReport | VR-1 to VR-4 results | here | DiagramGeneration |
| ModelFolder | A numbered model folder | here | HierarchyManagement |
| HierarchyMetadata | Per-process metadata and index (kept from model 01) | here | HierarchyManagement |
| ProcessNode | One participant in the metadata (kept from model 01) | here | HierarchyMetadata |
| MigrationReport | Preview or report of a conversion | here | MigrationTools |
| OrgModelMapPage | The map page | here | OrgModelMapBuild |
| ParticipantStereotype | Actor, boundary, control or entity (kept from model 01) | here | CollaborationDiagram |

## Carry-Down Exclusions

| Class | Reason |
|---|---|
| OrgModel | This model holds the tree's folders (ModelFolder) and metadata (HierarchyMetadata), not the whole OrgModel |

## Relationships to Other Models

- HierarchyMetadata **describes** OrgModel ([model 01](../../domain-model.md)).
- CollaborationDiagram **is drawn from** DomainConcepts ([model 01](../../domain-model.md)).
- The Compliance and Validation stage ([07](../../07/main.md)) reads BoundaryValidationReport.

## Business Rules

1. Only a control participant may be decomposed (VR-3).
2. Exactly one external actor sends into a boundary (VR-1), and its first message lands on a boundary participant (VR-2).
3. A boundary's participants should share one concern (VR-4, a warning only).
4. Folders are named by number only; a model's name comes from its main.md heading.
5. A filled document is never overwritten by a stub generator without confirmation (Content Guard).
6. The metadata is refreshed before the map is built.
