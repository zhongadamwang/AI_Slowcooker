<!-- Identifier: D-03 -->

# 03 - Org Model Maintenance and Viewing — Domain Model

**Hierarchy Level**: 0

The artifacts of the maintenance cycle. OrgModel and HierarchyMetadata are also defined in [model 01](../01/domain-model.md) and [01/05/01](../01/05/01/domain-model.md), and OrgModelMapPage in [01/05/01](../01/05/01/domain-model.md); model 01 is not an ancestor of model 03, so they are summarized here with those models as the authority (DD-006, point 3).

## Domain Class Diagram

```mermaid
classDiagram
    class ProjectAnalysis:::entity {
        +projectId: string
        +domainAlignment: path
        +integrationPlan: path
        +acceptedChanges: list
    }
    class OrgModel:::entity {
        +rootPath: path
        +processes: list
    }
    class HierarchyMetadata:::entity {
        +rootProcess: string
        +schemaVersion: string
        +nodes: list
    }
    class HierarchyIndex:::entity {
        +processes: list
        +models: list
        +generatedAt: datetime
    }
    class OrgModelMapPage:::entity {
        +path: path
        +models: list
        +warnings: list
    }
    ProjectAnalysis --> OrgModel : changes
    HierarchyMetadata --> OrgModel : describes
    HierarchyIndex "1" --> "1..*" HierarchyMetadata : indexes
    OrgModelMapPage --> HierarchyIndex : built from

    classDef actor fill:#e1f5fe
    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

## Entities

| Class | What it is | Defined | Owner |
|---|---|---|---|
| ProjectAnalysis | A project's accepted changes | here | ProjectAnalysis |
| OrgModel | The organization's models (summary) | [model 01](../01/domain-model.md) | ModelUpdate |
| HierarchyMetadata | Per-process metadata (summary) | [01/05/01](../01/05/01/domain-model.md) | MetadataRefresh |
| HierarchyIndex | The tree's index | here | MetadataRefresh |
| OrgModelMapPage | The map page (summary) | [01/05/01](../01/05/01/domain-model.md) | MapBuild |

## Relationships to Other Models

- ProjectAnalysis is made of the IntegrationPlan and related plans of [01/06](../01/06/domain-model.md).
- HierarchyMetadata **describes** OrgModel, as in [01/05/01](../01/05/01/domain-model.md).

## Business Rules

1. Only accepted changes are applied.
2. The metadata is refreshed after every change to the model documents, and before the map is built.
3. A model's name comes from its main.md heading; to rename it, remove and rebuild its metadata file.
4. The map is rebuilt, never edited by hand.
