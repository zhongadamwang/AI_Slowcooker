<!-- Identifier: C-03 -->

# 03 - Org Model Maintenance and Viewing — Collaboration

**Hierarchy Level**: 0
**Diagram Status**: Generated 2026-12-13 (PRJ-10 T08)
**Source Requirements**: PRJ-10 R-012, R-013, R-020, R-025 to R-028; [target structure](../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md) section 6

## Participants

- **Developer** (actor): Runs the iteration project and asks the AI Assistant for this work.
- **AI Assistant** (boundary): The role that runs the skills for the Developer (DD-003).
- **Org Model Update** (control): `edps-orgmodel-update`: applies accepted changes to the model documents.
- **Metadata Refresh** (control): `edps-hierarchy-management`'s `build_metadata.py --index`: rebuilds each process's metadata and the index.
- **Map Build** (control): `edps-org-model-map`: builds the single-file map page.
- **Project Analysis** (entity): A finished project's alignment and integration plans.
- **Org Model** (entity): The model documents in `OrgDocument/orgModel`.
- **Hierarchy Metadata** (entity): Each process's `hierarchy-metadata.json`.
- **Hierarchy Index** (entity): `hierarchy-index.md/.json` for the whole tree.
- **Org Model Map Page** (entity): The `org-model-map.html` page.

## Interaction Diagram

```mermaid
sequenceDiagram
    %% Stereotypes: Developer=actor | AIAssistant=boundary | ModelUpdate=control, MetadataRefresh=control, MapBuild=control | ProjectAnalysis=entity, OrgModel=entity, HierarchyMetadata=entity, HierarchyIndex=entity, OrgModelMapPage=entity
    participant Developer@{ "type": "actor", "label": "Developer" }

    box Org Model Maintenance
        participant AIAssistant@{ "type": "boundary", "label": "AI Assistant" }
        participant ModelUpdate@{ "type": "control", "label": "Org Model Update" }
        %% Disposition: ModelUpdate → leaf-by-decision — one skill, modeled in 01/06 and 01/05/01; not decomposed further (PRJ-10 DD-005)
        participant MetadataRefresh@{ "type": "control", "label": "Metadata Refresh" }
        %% Disposition: MetadataRefresh → leaf-by-decision — one skill, modeled in 01/06 and 01/05/01; not decomposed further (PRJ-10 DD-005)
        participant MapBuild@{ "type": "control", "label": "Map Build" }
        %% Disposition: MapBuild → leaf-by-decision — one skill, modeled in 01/06 and 01/05/01; not decomposed further (PRJ-10 DD-005)
        participant ProjectAnalysis@{ "type": "entity", "label": "Project Analysis" }
        participant OrgModel@{ "type": "entity", "label": "Org Model" }
        participant HierarchyMetadata@{ "type": "entity", "label": "Hierarchy Metadata" }
        participant HierarchyIndex@{ "type": "entity", "label": "Hierarchy Index" }
        participant OrgModelMapPage@{ "type": "entity", "label": "Org Model Map Page" }
    end

    Developer->>AIAssistant: Update the org model from a project
    AIAssistant->>ModelUpdate: Apply accepted changes
    ModelUpdate->>ProjectAnalysis: Read alignment and integration plans
    ModelUpdate->>OrgModel: Update process, collaboration, domain model, vocabulary and test cases
    AIAssistant->>MetadataRefresh: Refresh the hierarchy metadata
    MetadataRefresh->>OrgModel: Read every model folder
    MetadataRefresh->>HierarchyMetadata: Write per-process metadata
    MetadataRefresh->>HierarchyIndex: Write the index
    AIAssistant->>MapBuild: Rebuild the map
    MapBuild->>HierarchyIndex: Read models and names
    MapBuild->>HierarchyMetadata: Read participants and classes
    MapBuild->>OrgModelMapPage: Write the single-file page
    AIAssistant-->>Developer: Page ready, with any warnings
    Developer->>OrgModelMapPage: Explore the updated model
```

## Key Interactions

- The cycle runs in a fixed order: update, refresh, build. The map reads only the metadata, so it shows nothing new until the refresh has run.
- A renamed model keeps its old name until its `hierarchy-metadata.json` is removed and rebuilt (PRJ-10 target structure).
- The detail of each step is modeled where the skill lives: [01/06](../01/06/main.md) for `edps-orgmodel-update` and [01/05/01](../01/05/01/main.md) for the metadata and the map. This model shows only the cycle.
