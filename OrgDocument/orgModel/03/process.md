<!-- Identifier: P-03 -->

# 03 - Org Model Maintenance and Viewing — Process Flow

**Hierarchy Level**: 0

```mermaid
flowchart TD
    A[Project finished, changes accepted] --> S1[1. Update the model documents]
    S1 --> S2[2. Refresh the metadata and index]
    S2 --> Q1{Invalid or old-naming models?}
    Q1 -->|Yes| F[Fix the folders]
    F --> S2
    Q1 -->|No| S3[3. Build the map]
    S3 --> Q2{Warnings?}
    Q2 -->|Yes| S1
    Q2 -->|No| S4[4. Explore the map]
    S4 --> Z[Model current and viewable]
```

## Process Description

### 1. Update the model documents
Apply the project's accepted changes to the affected models.

**Skill**: edps-orgmodel-update. **Test cases**: [tc-maint-001](test-cases/tc-maint-001.md)

### 2. Refresh the metadata and index
Rebuild each process's metadata and the tree's index from the folders.

**Skill**: edps-hierarchy-management (build_metadata.py). **Test cases**: [tc-maint-002](test-cases/tc-maint-002.md)

### 3. Build the map
Build the single-file map page from the refreshed metadata, and fix any warnings it reports.

**Skill**: edps-org-model-map. **Test cases**: [tc-maint-003](test-cases/tc-maint-003.md)

### 4. Explore the map
Open the page and check the changed models, entities and relationships.

**Skill**: edps-org-model-map (the page). **Test cases**: [tc-maint-004](test-cases/tc-maint-004.md)
