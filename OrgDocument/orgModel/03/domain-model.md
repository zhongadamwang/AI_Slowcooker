<!-- Identifier: D-03 -->

# 03 - Org Model Maintenance and Viewing — Domain Model

**Hierarchy Level**: 0

The artifacts of the maintenance cycle. OrgModel, HierarchyMetadata and OrgModelMapPage are organization master data, used by this process and by process 01: they are defined in the [organization's domain model](../domain-model.md) and referenced here by name.

## Domain Class Diagram

```mermaid
classDiagram
    class ProjectAnalysis:::entity {
        +projectId: string
        +domainAlignment: path
        +integrationPlan: path
        +acceptedChanges: list
    }
    class OrgModel:::entity
    class HierarchyMetadata:::entity
    class HierarchyIndex:::entity {
        +processes: list
        +models: list
        +generatedAt: datetime
    }
    class OrgModelMapPage:::entity
    ProjectAnalysis --> OrgModel : changes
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
| HierarchyIndex | The tree's index | here | MetadataRefresh |

## Relationships to Other Models

- ProjectAnalysis is made of the IntegrationPlan and related plans of [01/06](../01/06/domain-model.md).
- HierarchyMetadata **describes** OrgModel ([the organization's domain model](../domain-model.md)).

## Business Rules

1. Only accepted changes are applied.
2. The metadata is refreshed after every change to the model documents, and before the map is built.
3. A model's name comes from its main.md heading; to rename it, remove and rebuild its metadata file.
4. The map is rebuilt, never edited by hand.
