<!-- Identifier: V-05-01 -->

# 01 - Process Modeling and Hierarchy Boundary — Vocabulary

Terms used in this folder. Terms shared across the stages (Developer, AI Assistant, Org Model and the other top-level artifacts) are also defined in [model 01's vocabulary](../../vocabulary.md).

| Term | Definition | Synonyms | Notes |
|---|---|---|---|
| **Developer** | Runs the iteration project |  | Actor; see model 01 |
| **Process Modeling and Hierarchy** | The parent skill group (participant `ProcessModeling` in 01/05), which passes the Developer's requests to this level |  | Actor; HV-2, DD-008 |
| **AI Assistant** | The role that runs the skills for the Developer |  | Boundary; DD-003 |
| **Diagram Generation** | Drawing collaboration and class diagrams with `edps-diagram-generatecollaboration` |  | Control |
| **Hierarchy Management** | Decomposing control participants into sub-model folders with `edps-hierarchy-management` |  | Control |
| **Documentation Automation** | Writing a level's documents with `edps-documentation-automation` |  | Control |
| **Migration Tools** | Converting older model trees with `edps-migration-tools` |  | Control |
| **Org Model Map Build** | Building the map page with `edps-org-model-map` |  | Control |
| **Domain Concepts** | The project's extracted concepts |  | Class DomainConcepts; model 01 |
| **Collaboration Diagram** | A sequence diagram of a level's participants and messages |  | Class CollaborationDiagram |
| **Boundary Validation Report** | The VR-1 to VR-4 results for a diagram |  | Class BoundaryValidationReport |
| **Model Folder** | A numbered folder holding one model | Sub-model folder | Class ModelFolder |
| **Hierarchy Metadata** | Machine-readable record of a process's models and participants |  | Class HierarchyMetadata |
| **Process Node** | One participant's entry in the hierarchy metadata |  | Class ProcessNode |
| **Migration Report** | The list of renames and rewritten links from a conversion | Conversion report | Class MigrationReport |
| **Org Model Map Page** | The single-file page that shows the models, entities and relationships | Org model map | Class OrgModelMapPage |
| **Participant Stereotype** | Actor, boundary, control or entity |  | Class ParticipantStereotype |
| **Box Boundary** | A `box ... end` block grouping the participants of one boundary |  |  |
| **VR-1 to VR-4** | The four boundary rules: one external actor, boundary-first reception, control-only decomposition, cohesion | Boundary rules |  |
| **Decomposition** | Giving a control participant its own sub-model folder |  | `%% Decomposition:` comment |
| **Content Guard** | The check that stops a filled document being overwritten without confirmation |  |  |
| **Breadcrumb** | The ancestor links at the top of a model's main.md |  |  |
