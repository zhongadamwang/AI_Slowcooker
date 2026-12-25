<!-- Identifier: V-03 -->

# 03 - Org Model Maintenance and Viewing — Vocabulary

Terms used in this folder. Terms shared across the stages (Developer, AI Assistant, Org Model and the other top-level artifacts) are also defined in [model 01's vocabulary](../01/vocabulary.md).

| Term | Definition | Synonyms | Notes |
|---|---|---|---|
| **Developer** | Runs the maintenance after a project |  | Actor |
| **AI Assistant** | The role that runs the skills for the Developer |  | Boundary; PRJ-10 DD-003 |
| **Org Model Update** | Applying accepted changes with `edps-orgmodel-update` |  | Control |
| **Metadata Refresh** | Rebuilding the metadata and index with `build_metadata.py --index` | Refresh | Control |
| **Map Build** | Building the map page with `edps-org-model-map` |  | Control |
| **Project Analysis** | A finished project's alignment, integration plans and accepted changes |  | Class ProjectAnalysis |
| **Org Model** | The organization's process models | orgModel | Class OrgModel |
| **Hierarchy Metadata** | A process's machine-readable record of its models and participants |  | Class HierarchyMetadata |
| **Hierarchy Index** | The list of every process and model in the tree, with names and levels |  | Class HierarchyIndex |
| **Org Model Map Page** | The single-file page showing models, entities and relationships | Org model map | Class OrgModelMapPage |
| **Update-then-Map Cycle** | Update the documents, refresh the metadata, build and view the map | Maintenance cycle |  |
