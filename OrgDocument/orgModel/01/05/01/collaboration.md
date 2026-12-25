<!-- Identifier: C-05-01 -->

# 01 - Process Modeling and Hierarchy Boundary — Level 2

**Parent Process**: [05 - Design and Visualization Boundary](../collaboration.md)
**Hierarchy Level**: 2
**Decomposed From**: `ProcessModeling` (05 - Design and Visualization Boundary)
**Diagram Status**: Generated 2026-12-13 (PRJ-10 T06)
**Source Requirements**: PRJ-10 R-014 to R-019, R-025 to R-028; [target structure](../../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md) section 4

## Participants

- **Developer** (actor): Runs the iteration project and asks for this work through Process Modeling and Hierarchy.
- **Process Modeling and Hierarchy** (actor): The parent skill group in [01/05](../collaboration.md). It passes the Developer's requests to the AI Assistant and the results back (edps-hierarchy-validation HV-2; PRJ-10 DD-008).
- **AI Assistant** (boundary): The role that runs the skills for the Developer (DD-003).
- **Diagram Generation** (control): `edps-diagram-generatecollaboration`: draws collaboration and class diagrams and checks boundaries.
- **Hierarchy Management** (control): `edps-hierarchy-management`: decomposes a control participant into a sub-model folder and refreshes the metadata.
- **Documentation Automation** (control): `edps-documentation-automation`: writes a level's main, process, collaboration and domain-model documents.
- **Migration Tools** (control): `edps-migration-tools`: converts trees made with earlier skill versions.
- **Org Model Map Build** (control): `edps-org-model-map`: builds the single-file map page.
- **Domain Concepts** (entity): The project's extracted concepts, read as input.
- **Collaboration Diagram** (entity): A model folder's `collaboration.md`.
- **Boundary Validation Report** (entity): `boundary-validation-report.json`: results of VR-1 to VR-4.
- **Model Folder** (entity): A numbered model folder and its documents.
- **Hierarchy Metadata** (entity): `hierarchy-metadata.json` and the hierarchy index.
- **Migration Report** (entity): The preview or conversion report of `edps-migration-tools`.
- **Org Model Map Page** (entity): The `org-model-map.html` page.

## Interaction Diagram

```mermaid
sequenceDiagram
    %% Stereotypes: Developer=actor, ProcessModeling=actor | AIAssistant=boundary | DiagramGeneration=control, HierarchyManagement=control, DocumentationAutomation=control, MigrationTools=control, OrgModelMapBuild=control | DomainConcepts=entity, CollaborationDiagram=entity, BoundaryValidationReport=entity, ModelFolder=entity, HierarchyMetadata=entity, MigrationReport=entity, OrgModelMapPage=entity
    participant Developer@{ "type": "actor", "label": "Developer" }
    participant ProcessModeling@{ "type": "actor", "label": "Process Modeling and Hierarchy" }

    box Process Modeling
        participant AIAssistant@{ "type": "boundary", "label": "AI Assistant" }
        participant DiagramGeneration@{ "type": "control", "label": "Diagram Generation" }
        %% Disposition: DiagramGeneration → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant HierarchyManagement@{ "type": "control", "label": "Hierarchy Management" }
        %% Disposition: HierarchyManagement → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant DocumentationAutomation@{ "type": "control", "label": "Documentation Automation" }
        %% Disposition: DocumentationAutomation → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant MigrationTools@{ "type": "control", "label": "Migration Tools" }
        %% Disposition: MigrationTools → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant OrgModelMapBuild@{ "type": "control", "label": "Org Model Map Build" }
        %% Disposition: OrgModelMapBuild → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant DomainConcepts@{ "type": "entity", "label": "Domain Concepts" }
        participant CollaborationDiagram@{ "type": "entity", "label": "Collaboration Diagram" }
        participant BoundaryValidationReport@{ "type": "entity", "label": "Boundary Validation Report" }
        participant ModelFolder@{ "type": "entity", "label": "Model Folder" }
        participant HierarchyMetadata@{ "type": "entity", "label": "Hierarchy Metadata" }
        participant MigrationReport@{ "type": "entity", "label": "Migration Report" }
        participant OrgModelMapPage@{ "type": "entity", "label": "Org Model Map Page" }
    end

    Developer->>ProcessModeling: Model the processes for this project
    ProcessModeling->>AIAssistant: Model the processes for this project
    AIAssistant->>DiagramGeneration: Generate the collaboration diagram
    DiagramGeneration->>DomainConcepts: Read entities and relationships
    DiagramGeneration->>CollaborationDiagram: Write participants, boxes and messages
    DiagramGeneration->>BoundaryValidationReport: Write VR-1 to VR-4 results
    loop Each control participant to decompose
        AIAssistant->>HierarchyManagement: Decompose the participant
        HierarchyManagement->>ModelFolder: Create the numbered folder and stubs
        HierarchyManagement->>HierarchyMetadata: Record the node and refresh the index
        AIAssistant->>DocumentationAutomation: Write the level's documents
        DocumentationAutomation->>CollaborationDiagram: Read the level's diagram
        DocumentationAutomation->>ModelFolder: Replace the stubs
    end
    opt Tree made with earlier skill versions
        AIAssistant->>MigrationTools: Convert the folder names
        MigrationTools->>ModelFolder: Rename folders and rewrite links
        MigrationTools->>MigrationReport: Write the preview and report
    end
    AIAssistant->>OrgModelMapBuild: Build the map
    OrgModelMapBuild->>HierarchyMetadata: Read models, levels and names
    OrgModelMapBuild->>OrgModelMapPage: Write the page
    AIAssistant-->>ProcessModeling: Diagrams, folders and map ready
    ProcessModeling-->>Developer: Diagrams, folders and map ready
```

## Key Interactions

- The Developer's requests reach this level through **Process Modeling and Hierarchy**, the parent skill group, which hands them to the AI Assistant (HV-2).
- **Diagram Generation** writes the diagram and checks it in one step; in strict mode a VR-1 to VR-3 error stops the diagram.
- **Hierarchy Management and Documentation Automation** work as a pair for each decomposed participant: the first makes the folder and stubs, the second fills them (it never overwrites a filled file without asking).
- **Org Model Map Build** reads only the metadata, so the metadata is refreshed before the map is built.
